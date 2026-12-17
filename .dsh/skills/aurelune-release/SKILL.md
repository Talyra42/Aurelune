---
name: aurelune-release
description: 仅在用户明确要求为 Aurelune 发布、发版或打 Release（如“可以发布新版本了”“出个 release”）时使用。把用户认可的一批改动定成新版本，同步快照和文档，运行打包预检，推送版本标签，由 GitHub Actions CI 发布 Release，并校验下载附件。日常报告游戏问题、修 bug 或调配置时不要调用，也不要自动升版本、打标签或发 Release。
---

# Aurelune 发布新版本

## 何时使用

- **只有用户明确授权本次发布时才执行本技能**，例如“发布新版本”“可以发 Release 了”“这批差不多了，发吧”。
- 用户平时报告游戏问题、要求修配置/加模组/换文件，属于**日常维护**：只做那一件必要的修改、验证、提交并推送 `main`。不要主动优化整合包，不要顺便发版，不要自行决定版本号，不要推 `v*` 标签，不要创建或更新 GitHub Release。
- 发布是对 Public 仓库的公开动作。用户没有明确说发布时，不要把“改完了”“你要不要发布”当作授权；用户明确指定了版本号就使用该版本号（必须高于已发布版本）。
- 已发布的 tag 和附件不可原地替换。不要删除或移动已发布的 tag，也不要手工 `gh release upload --clobber` 来改已发布内容；内容或格式变了就发下一个版本。

## 固定结构

仓库根目录：`D:\Project\Talyra42\aurelune`（GitHub：`Talyra42/aurelune`，分支 `main`，Public）。

| 文件 | 作用 |
|---|---|
| `AGENTS.md` 第 4、6、10 节 | 工作区/临时实例/第三方内容/发布硬规矩；每次都先读 |
| `Aurelune\<version>\` | 唯一保留的最新快照；`<version>` 必须等于 `manifest.json.version` |
| `.github/scripts/build_release.py` | 校验快照并生成、自检 `Aurelune-<version>.zip` 的脚本 |
| `.github/workflows/release.yml` | 推 `v*` 标签时构建并发布 Release；`workflow_dispatch` 只试构建 artifact，不发布 |
| `.github/release-notes.md` | Release 说明模板，由脚本填入当前版本/大小/校验值等占位符 |
| `Aurelune\releases\`、`dist\` | 仅本地临时产物，Git 已忽略；不要留在工作区或提交 |

本技能建立在 2026-12-17 的 `v0.11.0` 基线上：当时最新 Release 是 `v0.11.0`，zip 为 320.2 MiB，SHA-256 为 `99562d14120384a08c898a9c8173b707697277c74f348583c9770e7d386f1109`，已在库外隔离的 HMCL 3.17.3 实际导入安装成功（只验证安装，没有启动游戏）。以后的版本以当前仓库和 Release 事实为准，不要照抄这些数字。

## 固定规则

1. **日常不改版本号。** 平时修复先累积在 `main` 的当前快照目录里，`manifest.json.version` 和目录名保持上次发布的版本；只在用户明确要求发布时由本技能统一确定新版本。未发布的 `main` 内容比 Release 新是正常状态。
2. **版本语义**：`PATCH` 修 bug/配置/键位/纯文档或打包维护；`MINOR` 加模组、加玩法或明显扩展现有内容；`MAJOR` 只有不兼容大改才用。按**上次 Release 标签以来的整批改动**定级；用户明确指定版本号时以用户为准。
3. **只用 Git 标签触发的 CI 发布。** 标签必须是 `v<manifest.version>`，指向最终发布提交（`main` 的 HEAD）。不要手工做 zip 上传或靠本地 `dist` 替代。`workflow_dispatch` 只用来试构建，不产生 Release。
4. **只保留最新快照**：版本升级用重命名，不复制旧目录；Git 记录历史。不要打包/提交世界、日志、`saves\`、`screenshots\`、YSM `builtin`/`cache` 等运行残留。
5. **不改写已推送历史和已发布版本**。所有临时验证放在 `%TEMP%\aurelune-mc-debug\<日期>-<主题>\` 并在结束清理；不要直接删共享的系统 TEMP 目录。

## 流程

### 1. 确认要发布的内容

1. 读 `AGENTS.md`、根 `README.md`、当前版本目录的 `manifest.json` 和相关 `CHANGELOG.md`。
2. 检查状态；有未提交改动先弄清楚，不要把它们混进发布提交：

   ```powershell
   git status --short --untracked-files=all
   git fetch origin --tags --prune
   git log -1 --oneline
   git rev-parse HEAD
   git rev-parse origin/main
   git tag --sort=-v:refname
   gh release list -R Talyra42/aurelune --limit 5
   ```

3. 找到最新已发布版本标签（通常是最新的 `v*` Release）。检查自那以后累积的改动：

   ```powershell
   git log --oneline <last-release-tag>..HEAD
   git diff --stat <last-release-tag>..HEAD
   ```

   - 若 `HEAD` 就是最新 Release 指向的提交、没有新内容：不要空发一个 Release，直接告诉用户没有新的可发布内容。
   - 若只有仓库级文档、本技能或 CI 模板/脚本有变化、`git diff --stat <last-release-tag>..HEAD -- Aurelune/` 为空（整合包快照内容没有变化）：没有新的整合包可发，不要为内部维护升版本或发 Release；如果用户只是想验证打包流程，最多按 AGENTS 第 10 节用 `workflow_dispatch` 做试构建 artifact 并说明这不发布 Release。
   - 若还有未完成的修复/验证，先完成再发；不要发布损坏或未验证的树。
   - 确认 `main` 工作树干净且已与 `origin/main` 同步；发布提交可以在下一步产生，随后再推 `main`。

### 2. 定版本并同步快照/文档

- 若 `manifest.json.version` 已高于最新已发布版本（之前某次已经准备好但没发），核对后沿用，不要重复升。
- 否则以最新已发布版本为基线，按整批改动选择下个版本（默认 `PATCH`；见固定规则）。
- 用一次版本提交完成下列同步（只改与本次版本有关的现值，保留 `CHANGELOG.md` 里的历史版本记录）：
  1. 重命名唯一快照目录，例如 `git mv Aurelune\<old> Aurelune\<new>`；不要留下旧目录。
  2. `Aurelune\<new>\manifest.json`：更新 `version`；必要时同步 `mod_count`、说明/特性/测试记录。`name`、`tagline`、Minecraft/Forge/Java 等继续准确。
  3. `Aurelune\<new>\CHANGELOG.md`：顶部新增 `## <new> — YYYY-MM-DD`，概述自上次发布以来的用户可见改动；历史条目保留。根 `README.md` 的当日维护摘要可补一行。
  4. 版本 README：标题版本、`Aurelune-<new>.zip` 附件名、默认实例名 `Aurelune <new>`、当前版本相关链接；玩家安装步骤保持正确。
  5. 根 `README.md`、`AGENTS.md` 以及其它现行文档里的当前版本号、目录树/路径/状态、Release 链接；用 `git grep -n "<old>"` 逐项判断，历史记录不要误改。
  6. 如果本轮增删/替换了模组：确保 `MODLIST.txt`、`SHA256SUMS.txt`（只列 `mods\` 的 80 个 jar）与 `manifest.json.mod_count` 一致；第三方内容变化时同步 `NOTICE.md`。这些部分通常在日常修复时已更新，这里做最终核对。
  7. 如发布说明里的功能/模组数量/加载器版本等事实已变，更新 `.github/release-notes.md` 模板；不要把未实际做过的测试写进验证声明。`build_release.py` 会给模板填 `$title`、`$version`、`$asset`、`$sha_asset`、`$sha256`、`$size_mb`、`$mod_count`、`$minecraft`、`$loader`、`$loader_version`、`$java`、`$tag`、`$repo_url`、`$author`；改模板/占位符时同步改脚本并从临时输出读一遍生成的 `release-notes.md`。
  8. 不要在模板、README 或回复里声称未做过的验证。`0.11.0` 的 HMCL 3.17.3 安装记录只属于那个版本；新版本如未重新导入，不能写成“本版本已实测”。

### 3. 打包预检与验证

1. 使用会话提供的 Python（`load_workspace_dependencies` 返回的 bundled `python.exe`；本机系统 `python` 不在 PATH），**输出到库外临时目录**：

   ```powershell
   & $py .github\scripts\build_release.py --output-dir "$env:TEMP\aurelune-mc-debug\<YYYY-MM-DD>-release\dist"
   ```

   脚本必须退出 0，并打印 `Verified <N> mod jars against MODLIST.txt and SHA256SUMS.txt`、`CurseForge manifest verified: Minecraft ... / Forge ...; <N> bundled jars under overrides/mods/`、zip 大小和 SHA-256。任何校验失败都停下修好，不要削弱校验或绕过脚本。

2. 根据本批改动按 `AGENTS.md` 做必要验证：
   - 加了/换了模组：必须按第 6 节用库外临时实例启动到主菜单、读日志确认无致命错误、核对模组数；最好新建一次性世界。不能把历史验证当本版结果。
   - 只改配置/键位/文档：至少完成上面的脚本校验；能实测就实测，并在汇报中写清验证范围。
   - 需要启动器安装验证时，按 `AGENTS.md` 第 4.3 节在 `%TEMP%\aurelune-mc-debug\<日期>-<主题>\` 建完全隔离的 HMCL 数据/实例，测完关闭进程并删整个临时目录；不要打开玩家正式世界或用真实 HMCL 配置。
3. 查看一次生成的 `release-notes.md` 确认占位符全替换、版本/大小/校验值正确；不要提交临时 zip。
4. 清理临时目录，确认 `git status --short --untracked-files=all` 只剩这次版本提交应有的文件（随后全部提交），没有 `dist\`、`.hmcl\`、日志、下载文件、`__pycache__`。

### 4. 提交发布版本并推送 main

只暂存明确的版本/文档/脚本文件，提交并推送：

```powershell
git add <明确的路径...>
git diff --cached --stat
git commit -m "发布：Aurelune <new>"
git push origin main
git status --short --untracked-files=all
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

必须满足：工作树干净、`HEAD == origin/main`、`manifest.json.version == <new>`、快照目录名 `== <new>`。推送 `main` 本身不会触发 Release 工作流。

### 5. 推标签，让 CI 正式发布

先确认远端没有同名 tag / Release；存在就说明版本已用过，必须升下一个版本，不要覆盖：

```powershell
git ls-remote --tags origin refs/tags/v<new>
gh release view v<new> -R Talyra42/aurelune
```

确认都不存在后，创建带注释的标签并推送它触发工作流：

```powershell
git tag -a v<new> -m "Aurelune <new> — <tagline>"
git push origin v<new>
```

等 CI 完成（事件应为 `push`，分支/tag 为 `v<new>`）：

```powershell
gh run list -R Talyra42/aurelune --workflow release.yml --limit 5 --json databaseId,event,headBranch,headSha,status,conclusion,url
gh run view <run-id> -R Talyra42/aurelune --json status,conclusion,jobs,url
gh run view <run-id> -R Talyra42/aurelune --log-failed
```

必须看到 `completed / success`，日志里的 `ZIP SHA-256` 与第 3 步一致。**不要**在失败时强推/移动已发布 tag 或手工上传另一个 zip：
- 构建失败在发布之前且 Release 未创建：修根因；若必须重打同一个未发布 tag，先向用户说明并取得同意。
- 已生成 Release 或不完整附件：不要覆盖已发布版本；按规则升下一个版本并先和用户确认。CI 同提交重跑仅用于恢复自身幂等发布步骤，不改内容。

### 6. 验收正式 Release 附件

```powershell
gh release view v<new> -R Talyra42/aurelune --json name,tagName,url,isDraft,isPrerelease,publishedAt,assets
gh api repos/Talyra42/aurelune/releases/tags/v<new> --jq '.assets[] | [.name,.state,.size,.digest] | @tsv'
```

确认 Release 非草稿、非预发布，附件有且状态均为 `uploaded`：
- `Aurelune-<new>.zip`
- `Aurelune-<new>.zip.sha256`（内容为 `<sha256>  Aurelune-<new>.zip`）

把两个附件下载到库外临时目录，比较**实际下载文件**的 SHA-256 与 `.sha256`、GitHub API 的 digest、CI 日志、预检结果；不要只信文件名。PowerShell 可用 `Get-FileHash -Algorithm SHA256`，Linux/macOS 用 `sha256sum -c`。需要时用 bundled Python 再读一次下载 zip 的 `manifest.json`：`manifestType=minecraftModpack`、`version=<new>`、Minecraft/加载器版本正确、`overrides=overrides`、`files=[]`，`overrides/mods/` 下有预期数量的 jar，且没有 `overrides/manifest.json`、`overrides/SHA256SUMS.txt`、`saves`、`logs` 等。校验完删临时下载目录，确认工作区干净。

向用户最终汇报（中文、给结论）：Release 链接和 zip 直链、版本号、摘要改动、SHA-256、CI 成功链接、实际做过的验证和**没做的**（例如未重新启动游戏或未测其它启动器）、最终提交/标签。不要只说“成功了”而省略真实验证边界。

## 当前实现要点（排错时看）

- `build_release.py` 自动找 `Aurelune/*/manifest.json`，要求只有一个快照且目录名等于 manifest version；在 `GITHUB_REF_TYPE=tag` 时还要求 `GITHUB_REF_NAME == v<version>`。
- 它校验 80 个 jar（具体数量取 `mod_count`）与 `MODLIST.txt`、`SHA256SUMS.txt` 完全一致，检查 SHA-256，拒绝运行残留、符号链接和意外顶层文件，打包 `overrides/` 下内容以及根目录 `manifest.json`、`modlist.html`、`NOTICE.md`，再重开 zip 逐文件比对 SHA-256 和 CRC。
- zip 是自包含 CurseForge 清单：根 `manifest.json` 的 `name` 为 `Aurelune <version>`（HMCL 默认实例名），`minecraft.version` / `forge-<版本>` 来自快照 manifest，`files=[]`，全部内容在 `overrides/`。**快照的 `manifest.json` 和 `SHA256SUMS.txt` 不进 `overrides/`**，否则会和 HMCL 写入实例根目录的 CurseForge 清单冲突。
- 归档使用固定顺序、时间戳和权限，在同一平台可重复生成相同字节。工作流在 `ubuntu-latest` 用 `python3` 跑脚本，`actions/upload-artifact@v4` 上传 zip、sha256 和 release notes，只有 `github.ref_type == 'tag'` 才用内置 `GITHUB_TOKEN` 的 `contents: write` 权限执行 `gh release create`（已存在则 `edit` + `upload --clobber` 供同提交重跑）。
- `.github/release-notes.md` 的 `$placeholder` 由脚本 `render_release_notes` 填充；模板里不要出现 `$` 用于非占位符的写法（例如金额）。新增占位符要同时改模板和脚本，并从临时输出验证没有 `KeyError`/残留 `$name`。
- 日常修复完成后只推 `main`；任何 tag 推送都会实际公开 Release。不要把“提交修复”和“发布版本”混在同一个未确认动作里。
