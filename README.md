# Aurelune — Endless Odyssey

![Aurelune — Endless Odyssey 封面](Aurelune/cover.jpg)

> 名字取自 **Aure（金）** 与 **Lune（月）**：金月升起，远征无尽。  
> 维护约定见 [AGENTS.md](AGENTS.md)；整合包详情见 [Aurelune/README.md](Aurelune/README.md) 和 [0.11.0/README.md](Aurelune/0.11.0/README.md)。

- **本地 Git 仓库 / 整合包库**：`D:\Project\Talyra42\aurelune`，分支 `main`
- **GitHub 仓库（Public）**：[Talyra42/aurelune](https://github.com/Talyra42/aurelune) · SSH `git@github.com:Talyra42/aurelune.git`
- 当前整合包：**Aurelune 0.11.0 — Endless Odyssey** — Minecraft 1.20.1 / Forge 47.4.29 / Java 21 / 80 个模组
- 工作区只保留最新版本快照：`Aurelune\0.11.0\`
- 封面：`Aurelune\cover.jpg`（1600×900）；GitHub 社交预览：`Aurelune\social-preview.jpg`（1280×640）；HMCL 图标：`Aurelune\0.11.0\icon.jpg`（1024×1024）
- 当前工作区约 341 MB：其中 80 个模组 jar 占约 301 MB，光影包约 0.5 MB，女仆模型包 `tlm_custom_pack` 约 37 MB，其余是配置、脚本、文档与封面
- 本机已安装 HMCL 3.17.3（`D:\Game\HMCL`，库外）；玩家在库外活动实例 `Aurelune 0.11.0` 游玩，本仓库只是整合包库，不含实例和玩家世界。2026-12-18 的 EMC 全自动定价在库外临时 Forge 服务器验证，未打开玩家世界

## 下载与安装

- 正式安装包在 [GitHub Releases](https://github.com/Talyra42/aurelune/releases)：下载最新版本的 `Aurelune-0.11.0.zip`（可选同时下载 `.zip.sha256`）。**不要**下载仓库页面的 Source code 压缩包，那个不是可安装的整合包。
- 注意：当前 GitHub Release `v0.11.0` 仍是 2026-12-17 的构建（80 个模组；仍含精妙存储、不含 AutoEMC），**尚未包含 2026-12-18 的 AutoEMC 全自动定价与移除精妙存储等改动**；这些改动目前只在本地 `main` 和活动实例里。需要发版时请明确告知。
- **不用解压**。把 zip 直接拖入 HMCL 窗口，或使用「安装整合包 → 导入本地整合包文件」。HMCL 会按包内清单准备 Minecraft 1.20.1、Forge 47.4.29 和一个隔离的新实例，模组、光影、女仆模型、配置与键位全部随包安装。首次安装需要联网准备游戏与加载器；游戏使用 Java 21。
- 这是自包含的 CurseForge 格式整合包（`manifest.json` + `overrides/`），已在 HMCL 3.17.3 实际导入验证；其他支持该格式的启动器未逐一验证。已有手动实例和存档不会被改动，继续玩原来的存档就不用重新导入。
- zip 由 `.github/workflows/release.yml` 在推送 `v*` 标签时自动打包、校验并发布；在 Actions 页面手动运行只构建试用的 workflow artifact，不会发 Release。

2026-12-16 已按用户要求精简：**0.1.0–0.10.0 历史版本、旧 0.1.0 好友包、旧维护备份、YSM 运行缓存、上一轮的旧归档全部删除**。以后只保留最新版本，不再积压旧版本目录；每次改动交给 Git 记录。同日仓库由 `D:\Data\MC Modpacks` 迁至 `D:\Project\Talyra42\aurelune`，旧路径停用；版本内容未变。

## 维护与发版节奏

- **日常维护只由问题驱动**：玩家游玩中反馈问题后，只做针对性的最小必要修复并提交到 `main`，不主动优化整个整合包，也不会因为修完一批问题就自动发版。
- **只有用户明确表示“可以发布新版本了 / 发个 Release”时才发版**。此时维护者/代理会读取并执行 DSH 项目技能 [aurelune-release](.dsh/skills/aurelune-release/SKILL.md)：按上次 Release 以来的整批改动定版本（默认修复升 `PATCH`，加模组/玩法升 `MINOR`，不兼容大改升 `MAJOR`；用户指定版本号时以用户为准），同步 `manifest.json`、快照目录名、CHANGELOG 与安装文档，做打包预检并推送 `main` 与 `v<version>` 标签；GitHub Actions 随后构建 zip、发布 Release，最后核对下载附件与 SHA-256。
- **日常修复期间保持上次发布时的版本号和快照目录名**，暂不改版本号是正常的分批发布状态；是否发版只由用户决定。只在仓库文档/技能/CI 模板有变化、快照内容没变时，也不需要为此新发一个 Release。
- 底层仍是可重复的脚本和 CI：`.github/scripts/build_release.py` 负责校验与生成 zip，`.github/workflows/release.yml` 由 `v*` 标签触发发布（在 Actions 页面手动运行只做试构建 artifact，不创建 Release）。未明确授权发布时，不要推版本标签或手工创建 Release。

## Git 仓库

### 仓库与推送

- 远程 `origin`：`git@github.com:Talyra42/aurelune.git`
- 公开页面：<https://github.com/Talyra42/aurelune>（Public，默认分支 `main`）
- 本地 `main` 与远程同步；以后每次修改：

```powershell
git status --short                 # 看改了什么、有没有不该出现的文件
git diff --stat                    # 看改动规模
git add <明确的文件或目录>         # 不要用 git add -A 盲加
git commit -m "修复：......"
git push
```

### 跟踪与忽略

| 内容 | 是否进 Git | 说明 |
|---|---|---|
| `AGENTS.md`、`README.md`、`NOTICE.md`、`.gitignore`、`.gitattributes` | 跟踪 | 规范、第三方声明与仓库配置 |
| `.github\` | 跟踪 | CI 发布工作流、打包脚本与 Release 说明模板（不进入整合包快照） |
| `.dsh\skills\aurelune-release\SKILL.md` | 跟踪 | DSH 项目技能：只在用户明确要求发版时使用（不进入整合包快照） |
| `Aurelune\cover.jpg`、`Aurelune\social-preview.jpg` | 跟踪 | 1600×900 封面与 1280×640 GitHub 社交预览 |
| `0.11.0\README.md`、`manifest.json`、`CHANGELOG.md`、`EMC定价说明.md`、`MODLIST.txt`、`SHA256SUMS.txt`、`options.txt`、`icon.jpg` | 跟踪 | 版本说明、机器信息、模组清单与校验、1024×1024 HMCL 图标 |
| `0.11.0\config\`（不含 YSM 运行缓存）、`defaultconfigs\` 的实际文件 | 跟踪 | 配置；空目录 Git 不跟踪 |
| `0.11.0\tlm_custom_pack\` | 跟踪 | 37 MB 女仆模型包（资源本体） |
| `0.11.0\mods\*.jar`（80 个，约 301 MB）、`0.11.0\shaderpacks\*.zip`（1 个） | **跟踪** | 公开仓库完整收录，版权与许可见 [NOTICE.md](NOTICE.md) |
| `Aurelune\releases\`、`dist\` | 忽略 | 本地临时包与 CI 工作目录；正式发布走 GitHub Releases，不提交进 Git |
| YSM 的 `config\yes_steve_model\builtin\`、`cache\` | 忽略 | 启动时生成/清空的运行缓存，已从快照删除 |
| `.hmcl\`、`.minecraft\`、`logs\`、`saves\`、`screenshots\`、`*.log`、`*.tmp`、`*.bak`、`config\spark\tmp\` 等 | 忽略 | 运行/调试残留，不能留在工作区，更不能提交 |

- Git 跟踪全部当前工作区文件（约 341 MB，含 80 个模组 jar、光影包、女仆模型包、配置、脚本、文档及封面/图标）；只忽略运行残留、打包临时产物和缓存。
- `.gitattributes` 使用 `* -text`，避免 Windows/Linux 之间自动改行尾。
- 仓库为 Public。第三方模组、光影和模型资源归原作者所有，适用各自许可证；本仓库不主张拥有或再授权它们。详见 [NOTICE.md](NOTICE.md) 与下方声明。

### 使用与第三方内容声明（摘要）

- 本仓库是非官方玩家整合包库，与 Mojang/Microsoft、Forge 或任何模组作者无隶属关系；Minecraft 及相关商标归各自所有者。
- 为便于直接获取与复现，仓库收录了当前 `0.11.0` 的完整内容，包括 `mods\*.jar`、`shaderpacks\*.zip`、`tlm_custom_pack\` 和配置。这些第三方文件的版权属于各自作者，并受各自许可证约束；其中 YSM、Favorite Items、AvaritiaNeo、Blue Skies、精妙背包 / 精妙核心等为 All Rights Reserved。文件在仓库中不代表已转为开源，也不代表作者认可本整合包。
- 本仓库不声称拥有第三方文件，也不对其授予超出原许可证的权利。用于商业用途、再次分发或公开分支前，请向对应作者/项目确认授权。
- 权利人如对收录或署名有异议，请通过 [GitHub Issues](https://github.com/Talyra42/aurelune/issues) 或 [@Talyra42](https://github.com/Talyra42) 联系，写明文件路径和诉求；我们会更正或移除相关文件。完整中英文声明见 [NOTICE.md](NOTICE.md)。

### 提交约定

- 一次提交只做一件事，信息写清楚，例如：`修复：中键整理保留收藏位`、`升级：0.11.0 文档更新`、`整理：移除运行残留`。
- 改完 → 验证 → 再提交；不要把临时日志、测试世界、缓存、下载文件提交进去。
- 只做文件整理/文档修正且不改发布内容时不升版本号；用提交信息记录即可。
- 只保留最新版本目录：未来升级时准备好新版本、更新文档并验证，再在同一轮改动中移除旧版本目录并提交；历史由 Git 记录。

## 目录结构

```text
D:\Project\Talyra42\aurelune\
├── .git\                     # 本地 Git 仓库元数据（不上传为文件）
├── .github\
│   ├── release-notes.md       # Release 页面说明模板
│   ├── scripts\build_release.py  # 从快照生成并校验可拖入 HMCL 的 zip
│   └── workflows\release.yml  # 推送 v* 标签时打包并发布 Release
├── .dsh\skills\aurelune-release\SKILL.md  # DSH 项目技能：用户明确要求发版时使用
├── .gitattributes
├── .gitignore
├── AGENTS.md
├── NOTICE.md
├── README.md
└── Aurelune\
    ├── cover.jpg              # 1600×900 封面（Git 跟踪）
    ├── social-preview.jpg     # 1280×640 GitHub 社交预览
    ├── README.md
    └── 0.11.0\               # 唯一保留的版本快照
        ├── config\
        ├── defaultconfigs\
        ├── mods\             # 80 个模组 jar（已纳入 Git，第三方许可见 NOTICE）
        ├── resourcepacks\
        ├── shaderpacks\      # 光影 zip（已纳入 Git）
        ├── tlm_custom_pack\  # 女仆模型包（Git 跟踪）
        ├── CHANGELOG.md
        ├── EMC定价说明.md
        ├── icon.jpg
        ├── manifest.json
        ├── MODLIST.txt
        ├── options.txt
        ├── README.md
        └── SHA256SUMS.txt
```

## 目录整洁与调试（摘要）

完整规则见 [AGENTS.md](AGENTS.md) 第 4 节：

- 工作区根目录只允许 `AGENTS.md`、`README.md`、`NOTICE.md`、`.gitignore`、`.gitattributes`、`.git\`、仅用于 CI 的 `.github\`、DSH 项目技能 `.dsh\skills\aurelune-release\SKILL.md` 和整合包目录；整合包目录只留 `README.md`、`cover.jpg`、`social-preview.jpg` 和最新版本目录。
- 运行日志、`.hmcl\`、`.minecraft\`、`saves\`、`logs\`、`crash-reports\`、`screenshots\`、`config\spark\tmp\`、YSM 的 `builtin\`/`cache\` 等都不属于整合包，不得留在工作区或提交。
- 需要调试时：把 `0.11.0` 复制到库外临时目录 `%TEMP%\aurelune-mc-debug\<日期>-<主题>\instance\`，用**新建的一次性世界**测试；不要从工作区根目录启动 HMCL / Java，不要把版本快照目录当 gameDir；结束必须删除临时目录。
- 当前没有正式玩家世界；世界、存档、HMCL 实例始终放库外，导入/删除世界前必须让用户确认。

## 当前整合包摘要

- 类型：ProjectE + Avaritia 长期生存 / 自由探索；无任务书、无 Create、无 AE2、无魔法模组
- EMC：2026-12-18 起**完全自动定价**（AutoEMC 2.0.1，移除全部手工价格表）；移除精妙存储后在 80 模组环境清空状态重算，服务器实测注册 3,574 条，覆盖 3,333 个物品与全部方块。自动结果包括村民 32 EMC、鞘翅 580 EMC、远古残骸 1,000,000,000,000 EMC；默认回退的其他影响见 [EMC定价说明](Aurelune/0.11.0/EMC定价说明.md)
- 物品保护：Favorite Items 收藏（`左 Alt + 左键`）；Client Sort 中键整理会保留收藏位
- 鼠标批量：Mouse Tweaks 负责滚轮转移、同类批量和拖拽分配
- 存储 / 自动化：汤姆的简易存储、Crafting Automat、Pretty Pipes；随身携带：精妙背包（必需前置精妙核心）
- 蓝图：Portable Blueprints 本地 NBT 修补版，跨存档导入导出，随蓝图保存机器/容器配置
- 世界与维度：Terralith、Incendium、Nullscape、Blue Skies、暮色森林、地下花园等
- 视觉：Oculus + Embeddium + Complementary Reimagined、YSM、3D Skin Layers、女仆

更完整的模组列表、键位、安装说明见 [整合包 README](Aurelune/README.md) 和 [0.11.0 README](Aurelune/0.11.0/README.md)；价格规则见 [EMC定价说明](Aurelune/0.11.0/EMC定价说明.md)。

## 版本号与文档

- 版本号使用 `MAJOR.MINOR.PATCH`：`MINOR` 加模组/改玩法，`PATCH` 修 bug/配置/键位/文档，`MAJOR` 不兼容大改。
- 日常修复不改版本号；只有用户明确要求发布时，才由 `aurelune-release` 技能按这一批改动定级并同步更新 `manifest.json`、`CHANGELOG.md`、版本目录 `README.md`、版本目录名以及当前版本相关引用。`MODLIST.txt`、`SHA256SUMS.txt` 随实际模组改动及时更新，打包脚本每次都会核对；只整理文件不另升版本号。
- 正式发布固定由 CI 生成：发版技能推送 `main` 和与 `manifest.json` 中 `version` 一致的标签 `vX.Y.Z`（当前已发布 `v0.11.0`）。工作流重新校验模组清单与哈希、生成 `Aurelune-X.Y.Z.zip` 和 `.zip.sha256`，并发布到 GitHub Releases。`Aurelune\releases\` 和 `dist\` 被 Git 忽略，只放临时产物，不再作为正式发布渠道。每次公开更新前确认 [NOTICE.md](NOTICE.md) 和第三方署名仍准确。

---

维护红线与详细规范以 [AGENTS.md](AGENTS.md) 为准：不删除玩家世界/正式存档（需明确确认并备份）、不把 Fabric/NeoForge jar 放入 Forge、不把模组放入 `.minecraft/mods` 根目录、不在运行中的世界直接编辑、不在库内留下运行残留。
