#!/usr/bin/env python3
"""Build a self-contained CurseForge-format zip for Aurelune releases.

The archive uses the standard CurseForge manifest layout (manifest.json plus
overrides/). HMCL recognizes it as a local modpack and installs Minecraft,
Forge and every bundled override into a new isolated instance. No files are
downloaded from CurseForge by this script.

Only the Python standard library is used. The archive is assembled with
stable ordering, timestamps and permissions so repeated builds on the same
platform produce the same bytes.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path, PurePosixPath
from string import Template


REPO_ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT_PARENT = REPO_ROOT / "Aurelune"
SCRIPTS_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = SCRIPTS_DIR.parent / "release-notes.md"

DEFAULT_REPO = "Talyra42/aurelune"
DEFAULT_AUTHOR = "Talyra42"
FIXED_ZIP_TIME = (2026, 12, 16, 0, 0, 0)

# Snapshot directories copied to overrides/. Empty directories are not stored.
SNAPSHOT_DIRS = (
    "config",
    "defaultconfigs",
    "mods",
    "resourcepacks",
    "shaderpacks",
    "tlm_custom_pack",
)

# Player-facing files copied to overrides/. manifest.json is deliberately NOT
# copied: HMCL writes its own CurseForge instance manifest.json at the instance
# root and the two formats must not collide. SHA256SUMS.txt is repository
# metadata, so it stays in the repository as well.
SNAPSHOT_DOCS = (
    "README.md",
    "CHANGELOG.md",
    "EMC定价说明.md",
    "MODLIST.txt",
    "options.txt",
    "icon.jpg",
)
SNAPSHOT_METADATA = ("manifest.json", "SHA256SUMS.txt")

# Runtime-only paths must never be present in a release build.
RUNTIME_ONLY_PATHS = (
    "config/yes_steve_model/builtin",
    "config/yes_steve_model/cache",
    "config/spark/tmp",
)

ROOT_ENTRIES = ("NOTICE.md", "manifest.json", "modlist.html")


class BuildError(Exception):
    """A user-facing validation failure."""


def fail(message: str) -> None:
    raise BuildError(message)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_stream(stream) -> str:
    digest = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        digest.update(chunk)
    return digest.hexdigest()


def find_snapshot() -> Path:
    candidates = sorted(SNAPSHOT_PARENT.glob("*/manifest.json"))
    if len(candidates) != 1:
        fail(
            "expected exactly one version snapshot under Aurelune/ with a manifest.json; "
            f"found {len(candidates)}"
        )
    snapshot = candidates[0].parent
    if snapshot.parent != SNAPSHOT_PARENT:
        fail(f"snapshot is outside {SNAPSHOT_PARENT}: {snapshot}")
    return snapshot


def load_manifest(snapshot: Path) -> dict:
    try:
        manifest = json.loads((snapshot / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"cannot read snapshot manifest.json: {exc}")
    for key in ("name", "tagline", "version", "minecraft", "loader", "loader_version", "mod_count", "java"):
        if key not in manifest:
            fail(f"manifest.json is missing required field: {key}")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest["version"])):
        fail(f"manifest version is not MAJOR.MINOR.PATCH: {manifest['version']!r}")
    if manifest["loader"].lower() != "forge":
        fail(f"this packager expects Forge in manifest.json, got {manifest['loader']!r}")
    if snapshot.name != manifest["version"]:
        fail(f"snapshot directory {snapshot.name!r} does not match manifest version {manifest['version']!r}")
    manifest.setdefault("author", DEFAULT_AUTHOR)
    return manifest


def validate_snapshot(snapshot: Path, manifest: dict) -> list[str]:
    allowed = set(SNAPSHOT_DIRS) | set(SNAPSHOT_DOCS) | set(SNAPSHOT_METADATA)
    unexpected = sorted(p.name for p in snapshot.iterdir() if p.name not in allowed)
    if unexpected:
        fail(
            "unexpected top-level entries in the snapshot (runtime leftovers or unknown files): "
            + ", ".join(unexpected)
        )
    for name in ("config", "mods"):
        if not (snapshot / name).is_dir():
            fail(f"required snapshot directory is missing: {name}/")
    for name in SNAPSHOT_DOCS:
        if not (snapshot / name).is_file():
            fail(f"required snapshot file is missing: {name}")
    for relative in RUNTIME_ONLY_PATHS:
        if (snapshot / relative).exists():
            fail(f"runtime-only path is present in the snapshot: {relative}")

    # Mod list and hashes are the source of truth for the bundled jars.
    mods_dir = snapshot / "mods"
    non_jars = sorted(p.name for p in mods_dir.iterdir() if not (p.is_file() and p.suffix.lower() == ".jar"))
    if non_jars:
        fail("non-jar entries found in mods/: " + ", ".join(non_jars))
    jars = sorted(p.name for p in mods_dir.iterdir() if p.is_file())
    if len(jars) != int(manifest["mod_count"]):
        fail(f"mods/ has {len(jars)} jars but manifest.json says mod_count={manifest['mod_count']}")

    listed = [
        line.strip()
        for line in (snapshot / "MODLIST.txt").read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    if len(listed) != len(set(listed)):
        fail("MODLIST.txt contains duplicate entries")
    if sorted(listed) != jars:
        missing = sorted(set(jars) - set(listed))
        extra = sorted(set(listed) - set(jars))
        fail(f"MODLIST.txt does not match mods/ (missing={missing}, extra={extra})")

    recorded: dict[str, str] = {}
    for line in (snapshot / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = line.split("  ", 1)
        if len(parts) != 2 or not re.fullmatch(r"[0-9a-f]{64}", parts[0]):
            fail(f"unexpected SHA256SUMS.txt line: {line!r}")
        if parts[1] in recorded:
            fail(f"duplicate SHA256SUMS.txt entry: {parts[1]}")
        recorded[parts[1]] = parts[0]
    expected_paths = {f"mods/{name}" for name in jars}
    if set(recorded) != expected_paths:
        fail("SHA256SUMS.txt must list exactly the jars present in mods/")
    for name in jars:
        if sha256_file(mods_dir / name) != recorded[f"mods/{name}"]:
            fail(f"SHA-256 mismatch for mods/{name}")
    return jars


def collect_override_files(snapshot: Path) -> list[tuple[str, Path]]:
    files: list[tuple[str, Path]] = []
    for name in SNAPSHOT_DOCS:
        files.append((f"overrides/{name}", snapshot / name))
    for dirname in SNAPSHOT_DIRS:
        root = snapshot / dirname
        if not root.is_dir():
            continue
        for path in sorted(root.rglob("*"), key=lambda p: p.relative_to(snapshot).as_posix()):
            if path.is_symlink():
                fail(f"symbolic link is not allowed in the snapshot: {path}")
            if path.is_dir():
                continue
            rel = path.relative_to(snapshot).as_posix()
            files.append((f"overrides/{rel}", path))

    notice = REPO_ROOT / "NOTICE.md"
    if not notice.is_file():
        fail("NOTICE.md is missing from the repository root")
    # The archive-root NOTICE.md is generated in main(); keep a copy inside the
    # installed instance as well.
    files.append(("overrides/NOTICE.md", notice))
    return sorted(files, key=lambda item: item[0])


def make_curse_manifest(manifest: dict) -> dict:
    loader_id = f"{manifest['loader'].lower()}-{manifest['loader_version']}"
    return {
        "manifestType": "minecraftModpack",
        "manifestVersion": 1,
        # HMCL uses the manifest name as the default instance name. Keep the
        # version in it so it matches the pack's naming convention and a later
        # release will not install over this instance by default.
        "name": f"{manifest['name']} {manifest['version']}",
        "version": manifest["version"],
        "author": manifest["author"],
        "overrides": "overrides",
        "minecraft": {
            "version": manifest["minecraft"],
            "modLoaders": [{"id": loader_id, "primary": True}],
        },
        "files": [],
    }


def make_modlist_html(manifest: dict, jars: list[str]) -> str:
    title = html.escape(f"{manifest['name']} — {manifest['tagline']} {manifest['version']}")
    loader = html.escape(
        f"Minecraft {manifest['minecraft']} · {manifest['loader']} {manifest['loader_version']} · "
        f"Java {manifest['java']} · {len(jars)} 个模组"
    )
    items = "\n".join(f"      <li>{html.escape(name)}</li>" for name in jars)
    return (
        "<!DOCTYPE html>\n"
        '<html lang="zh-CN">\n'
        '<head><meta charset="utf-8"><title>' + title + "</title></head>\n<body>\n  <h1>"
        + title
        + "</h1>\n  <p>"
        + loader
        + "</p>\n  <p>ProjectE + Avaritia 长期成长、自由探索；所有模组、光影、女仆模型、配置与键位都随包提供。</p>\n"
        "  <ul>\n" + items + "\n  </ul>\n"
        "  <p>第三方文件的版权和许可见 NOTICE.md。</p>\n"
        "</body>\n</html>\n"
    )


def safe_zip_name(name: str) -> None:
    if "\\" in name or name.startswith("/") or name.endswith("/"):
        fail(f"unsafe archive entry name: {name!r}")
    if name in ("", ".", ".."):
        fail(f"unsafe archive entry name: {name!r}")
    parts = PurePosixPath(name).parts
    if any(part in ("", ".", "..") for part in parts):
        fail(f"unsafe archive entry name: {name!r}")
    if ":" in name:
        fail(f"unsafe archive entry name: {name!r}")


def write_archive(zip_path: Path, files: list[tuple[str, Path]], texts: dict[str, bytes]) -> None:
    entries = [(name, path, None) for name, path in files]
    entries += [(name, None, data) for name, data in texts.items()]
    entries.sort(key=lambda item: item[0])
    names = [item[0] for item in entries]
    if len(names) != len(set(names)):
        fail("duplicate archive entry names")
    for name in names:
        safe_zip_name(name)

    zip_path.parent.mkdir(parents=True, exist_ok=True)
    if zip_path.exists():
        zip_path.unlink()

    with zipfile.ZipFile(
        zip_path,
        "w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
        allowZip64=True,
    ) as archive:
        for name, path, data in entries:
            info = zipfile.ZipInfo(name, date_time=FIXED_ZIP_TIME)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            # Jars and zips are already compressed. Everything else is deflated
            # by the archive's compression settings.
            if data is not None or name.lower().endswith((".jar", ".zip")):
                info.compress_type = zipfile.ZIP_STORED
            else:
                info.compress_type = zipfile.ZIP_DEFLATED
            if data is not None:
                archive.writestr(info, data)
            else:
                assert path is not None
                with path.open("rb") as source, archive.open(info, "w") as target:
                    shutil.copyfileobj(source, target, length=1024 * 1024)


def verify_archive(
    zip_path: Path,
    files: list[tuple[str, Path]],
    texts: dict[str, bytes],
    expected_manifest: dict,
    expected_jars: int,
) -> None:
    expected_names = {name for name, _ in files} | set(texts)
    with zipfile.ZipFile(zip_path) as archive:
        infos = archive.infolist()
        names = [info.filename for info in infos]
        if len(names) != len(set(names)):
            fail("archive contains duplicate entry names")
        if set(names) != expected_names:
            fail("archive entries do not match the expected snapshot files")
        for name in names:
            safe_zip_name(name)
            if name not in ROOT_ENTRIES and not name.startswith("overrides/"):
                fail(f"unexpected root entry in archive: {name}")
        for forbidden in (
            "overrides/manifest.json",
            "overrides/SHA256SUMS.txt",
            "overrides/saves/",
            "overrides/logs/",
            "overrides/crash-reports/",
            "overrides/config/yes_steve_model/builtin/",
            "overrides/config/yes_steve_model/cache/",
            "overrides/config/spark/tmp/",
        ):
            if any(name == forbidden or name.startswith(forbidden) for name in names):
                fail(f"forbidden archive entry present: {forbidden}")
        bad = archive.testzip()
        if bad is not None:
            fail(f"CRC check failed for archive entry: {bad}")
        parsed_manifest = json.loads(archive.read("manifest.json").decode("utf-8"))
        if parsed_manifest != expected_manifest:
            fail("archived manifest.json does not match the generated CurseForge manifest")
        archived_jars = [name for name in names if name.startswith("overrides/mods/") and name.endswith(".jar")]
        if len(archived_jars) != expected_jars:
            fail(f"archive contains {len(archived_jars)} mod jars, expected {expected_jars}")
        for name, data in texts.items():
            if archive.read(name) != data:
                fail(f"archived root file differs from generated content: {name}")
        for arcname, source in files:
            with archive.open(arcname) as packed:
                if sha256_stream(packed) != sha256_file(source):
                    fail(f"archived file differs from snapshot: {arcname}")


def render_release_notes(manifest: dict, zip_path: Path, digest: str) -> str:
    repository = os.environ.get("GITHUB_REPOSITORY", DEFAULT_REPO)
    server = os.environ.get("GITHUB_SERVER_URL", "https://github.com").rstrip("/")
    version = manifest["version"]
    size_bytes = zip_path.stat().st_size
    values = {
        "title": f"{manifest['name']} {version} — {manifest['tagline']}",
        "version": version,
        "asset": zip_path.name,
        "sha_asset": zip_path.name + ".sha256",
        "sha256": digest,
        "size_mb": f"{size_bytes / (1024 * 1024):.1f}",
        "mod_count": str(manifest["mod_count"]),
        "minecraft": manifest["minecraft"],
        "loader": manifest["loader"],
        "loader_version": manifest["loader_version"],
        "java": manifest["java"],
        "tag": f"v{version}",
        "repo_url": f"{server}/{repository}",
        "author": manifest["author"],
    }
    template = Template(TEMPLATE_PATH.read_text(encoding="utf-8"))
    try:
        return template.substitute(values)
    except KeyError as exc:
        fail(f"release-notes.md references an unknown placeholder: {exc}")
        raise AssertionError("unreachable")


def write_github_output(path: str, values: dict[str, str]) -> None:
    with open(path, "a", encoding="utf-8", newline="\n") as stream:
        for key, value in values.items():
            if "\n" in value or "\r" in value:
                fail(f"GitHub output value contains a newline: {key}")
            stream.write(f"{key}={value}\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        default="dist",
        help="directory for the zip, checksum and release notes (default: dist)",
    )
    parser.add_argument("--github-output", help="append build outputs to this GITHUB_OUTPUT file")
    args = parser.parse_args()

    snapshot = find_snapshot()
    manifest = load_manifest(snapshot)
    version = manifest["version"]
    tag = f"v{version}"

    # On a tag build make sure the snapshot's version and the pushed tag agree.
    if os.environ.get("GITHUB_REF_TYPE") == "tag":
        actual_tag = os.environ.get("GITHUB_REF_NAME", "")
        if actual_tag != tag:
            fail(f"tag {actual_tag!r} does not match manifest version {version!r}; expected {tag!r}")

    jars = validate_snapshot(snapshot, manifest)
    files = collect_override_files(snapshot)
    curse_manifest = make_curse_manifest(manifest)
    texts = {
        "manifest.json": (json.dumps(curse_manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
        "modlist.html": make_modlist_html(manifest, jars).encode("utf-8"),
        "NOTICE.md": (REPO_ROOT / "NOTICE.md").read_bytes(),
    }

    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    zip_path = output_dir / f"{manifest['name']}-{version}.zip"
    sha_path = zip_path.with_name(zip_path.name + ".sha256")
    notes_path = output_dir / "release-notes.md"

    write_archive(zip_path, files, texts)
    verify_archive(zip_path, files, texts, curse_manifest, len(jars))
    digest = sha256_file(zip_path)
    sha_path.write_text(f"{digest}  {zip_path.name}\n", encoding="ascii", newline="\n")
    notes_path.write_text(render_release_notes(manifest, zip_path, digest), encoding="utf-8", newline="\n")

    values = {
        "version": version,
        "tag": tag,
        "title": f"{manifest['name']} {version} — {manifest['tagline']}",
        "zip_name": zip_path.name,
        "zip_path": str(zip_path),
        "sha_name": sha_path.name,
        "sha_path": str(sha_path),
        "notes_path": str(notes_path),
        "sha256": digest,
    }
    if args.github_output:
        write_github_output(args.github_output, values)

    print(f"Snapshot: {snapshot.relative_to(REPO_ROOT).as_posix()}")
    print(f"Verified {len(jars)} mod jars against MODLIST.txt and SHA256SUMS.txt")
    print(f"Packed {len(files) + len(texts)} entries into {zip_path}")
    print(f"ZIP size: {zip_path.stat().st_size / (1024 * 1024):.1f} MiB")
    print(f"ZIP SHA-256: {digest}")
    print(
        "CurseForge manifest verified: Minecraft "
        f"{manifest['minecraft']} / {manifest['loader']} {manifest['loader_version']}; "
        f"{len(jars)} bundled jars under overrides/mods/"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BuildError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
