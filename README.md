# Aurelune — Endless Odyssey

![Aurelune — Endless Odyssey 封面](Aurelune/cover.jpg)

> 名字取自 **Aure（金）** 与 **Lune（月）**：金月升起，远征无尽。  
> 维护约定见 [AGENTS.md](AGENTS.md)；整合包详情见 [Aurelune/README.md](Aurelune/README.md) 和 [0.11.0/README.md](Aurelune/0.11.0/README.md)。

- **本地 Git 仓库 / 整合包库**：`D:\Data\MC Modpacks`，分支 `main`
- **GitHub 仓库名：`aurelune`**（建议先建 **Private**，原因见下）
- 当前整合包：**Aurelune 0.11.0 — Endless Odyssey** — Minecraft 1.20.1 / Forge 47.4.29 / Java 21 / 80 个模组
- 工作区只保留最新版本快照：`Aurelune\0.11.0\`
- 封面：`Aurelune\cover.jpg`（1600×900）；HMCL 图标：`Aurelune\0.11.0\icon.jpg`（1024×1024）
- 当前工作区约 1,500 个文件、342 MB：其中 80 个模组 jar 占约 303 MB，光影包约 0.5 MB，女仆模型包 `tlm_custom_pack` 约 37 MB，其余是配置、文档与封面
- 当前 Windows 工作区没有 HMCL 实例和玩家世界；0.11.0 的历史验证来自旧 Linux 环境，**没有在 Windows 上实测启动**

2026-12-16 已按用户要求精简：**0.1.0–0.10.0 历史版本、旧 0.1.0 好友包、旧维护备份、YSM 运行缓存、上一轮的旧归档全部删除**。以后只保留最新版本，不再积压旧版本目录；每次改动交给 Git 记录。

## Git 仓库

### 首次上传到 GitHub

1. 在 GitHub 新建空仓库，名称填 **`aurelune`**，可见性选 **Private**；不要勾选添加 README、.gitignore 或 license（本地已有完整基线）。
2. 在本目录执行：

```powershell
git remote add origin https://github.com/<你的GitHub用户名>/aurelune.git
git push -u origin main
```

之后每次修改：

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
| `AGENTS.md`、`README.md`、`.gitignore`、`.gitattributes` | 跟踪 | 规范与仓库配置 |
| `Aurelune\cover.jpg` | 跟踪 | 1600×900 封面 |
| `0.11.0\README.md`、`manifest.json`、`CHANGELOG.md`、`EMC定价说明.md`、`MODLIST.txt`、`SHA256SUMS.txt`、`options.txt`、`icon.jpg` | 跟踪 | 版本说明、机器信息、模组清单与校验、1024×1024 HMCL 图标 |
| `0.11.0\config\`（不含 YSM 运行缓存）、`defaultconfigs\` 的实际文件 | 跟踪 | 配置；空目录 Git 不跟踪 |
| `0.11.0\tlm_custom_pack\` | 跟踪 | 37 MB 女仆模型包（资源本体） |
| `0.11.0\mods\*.jar`（80 个）、`0.11.0\shaderpacks\*.zip`（1 个） | **忽略，仅本地保留** | 约 304 MB；第三方模组/光影授权不一，不能公开分发 |
| `releases\*.zip` | 忽略 | 发布包体积大，不提交 |
| YSM 的 `config\yes_steve_model\builtin\`、`cache\` | 忽略 | 启动时生成/清空的运行缓存，已从快照删除 |
| `.hmcl\`、`.minecraft\`、`logs\`、`saves\`、`screenshots\`、`*.log`、`*.tmp`、`*.bak`、`config\spark\tmp\` 等 | 忽略 | 运行/调试残留，不能留在工作区，更不能提交 |

- Git 跟踪约 1,421 个文件、约 40 MB（主要是女仆模型包 + 文本配置/文档 + 封面/图标）。
- `.gitattributes` 使用 `* -text`，避免 Windows/Linux 之间自动改行尾。
- 仓库内含第三方模组配置与女仆模型资源。**保持 Private**；要公开前按 [AGENTS.md](AGENTS.md) 第 3、10 节检查 All Rights Reserved 模组和模型/资源包授权，且不要上传模组 jar、光影 zip 或发布包。

### 提交约定

- 一次提交只做一件事，信息写清楚，例如：`修复：中键整理保留收藏位`、`升级：0.11.0 文档更新`、`整理：移除运行残留`。
- 改完 → 验证 → 再提交；不要把临时日志、测试世界、缓存、下载文件提交进去。
- 只做文件整理/文档修正且不改发布内容时不升版本号；用提交信息记录即可。
- 只保留最新版本目录：未来升级时准备好新版本、更新文档并验证，再在同一轮改动中移除旧版本目录并提交；历史由 Git 记录。

## 目录结构

```text
D:\Data\MC Modpacks\
├── .git\                     # 本地 Git 仓库元数据（不上传为文件）
├── .gitattributes
├── .gitignore
├── AGENTS.md
├── README.md
└── Aurelune\
    ├── cover.jpg              # 1600×900 封面（Git 跟踪）
    ├── README.md
    └── 0.11.0\               # 唯一保留的版本快照
        ├── config\
        ├── defaultconfigs\
        ├── mods\             # 80 个模组 jar（Git 忽略，保留本地）
        ├── resourcepacks\
        ├── shaderpacks\      # 光影 zip（Git 忽略，保留本地）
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

- 工作区根目录只允许 `AGENTS.md`、`README.md`、`.gitignore`、`.gitattributes`、`.git\` 和整合包目录；整合包目录只留 README 和最新版本目录。
- 运行日志、`.hmcl\`、`.minecraft\`、`saves\`、`logs\`、`crash-reports\`、`screenshots\`、`config\spark\tmp\`、YSM 的 `builtin\`/`cache\` 等都不属于整合包，不得留在工作区或提交。
- 需要调试时：把 `0.11.0` 复制到库外临时目录 `%TEMP%\aurelune-mc-debug\<日期>-<主题>\instance\`，用**新建的一次性世界**测试；不要从工作区根目录启动 HMCL / Java，不要把版本快照目录当 gameDir；结束必须删除临时目录。
- 当前没有正式玩家世界；世界、存档、HMCL 实例始终放库外，导入/删除世界前必须让用户确认。

## 当前整合包摘要

- 类型：ProjectE + Avaritia 长期生存 / 自由探索；无任务书、无 Create、无 AE2、无魔法模组
- EMC：常见物品经扫描补价，当前约 3,183 条 EMC 值；村民统一 2,048 EMC；鞘翅 131,072 EMC；普通玻璃板 1 EMC
- 物品保护：Favorite Items 收藏（`左 Alt + 左键`）；Client Sort 中键整理会保留收藏位
- 鼠标批量：Mouse Tweaks 负责滚轮转移、同类批量和拖拽分配
- 存储 / 自动化：精妙存储、汤姆的简易存储、Crafting Automat、Pretty Pipes
- 蓝图：Portable Blueprints 本地 NBT 修补版，跨存档导入导出，随蓝图保存机器/容器配置
- 世界与维度：Terralith、Incendium、Nullscape、Blue Skies、暮色森林、地下花园等
- 视觉：Oculus + Embeddium + Complementary Reimagined、YSM、3D Skin Layers、女仆

更完整的模组列表、键位、安装说明见 [整合包 README](Aurelune/README.md) 和 [0.11.0 README](Aurelune/0.11.0/README.md)；价格规则见 [EMC定价说明](Aurelune/0.11.0/EMC定价说明.md)。

## 版本号与文档

- 版本号使用 `MAJOR.MINOR.PATCH`：`MINOR` 加模组/改玩法，`PATCH` 修 bug/配置/键位，`MAJOR` 不兼容大改。
- 每次版本变更同步更新 `manifest.json`、`CHANGELOG.md`、版本目录 `README.md`、`MODLIST.txt`、`SHA256SUMS.txt` 和版本目录名；只整理文件不升版本号。
- 发布包放 `Aurelune\releases\`（需要时再创建），不要替代版本目录，也不要提交进 Git；公开网络发布前先检查模组和资源授权。

---

维护红线与详细规范以 [AGENTS.md](AGENTS.md) 为准：不删除玩家世界/正式存档（需明确确认并备份）、不把 Fabric/NeoForge jar 放入 Forge、不把模组放入 `.minecraft/mods` 根目录、不在运行中的世界直接编辑、不在库内留下运行残留。
