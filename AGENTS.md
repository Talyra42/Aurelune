# AGENTS.md — Aurelune 维护约定（Windows + Git）

本文件适用于 Windows 工作区 `D:\Project\Talyra42\aurelune` 及其子目录中的 Minecraft 整合包工作。旧 Linux 环境的 `/mnt/CoreData/...`、`/home/...`、`/tmp/...` 路径已失效，只作历史说明，不得作为操作路径。

> 给未来的维护者/代理：  
> 先读本文件，再读根目录 `README.md`、对应整合包目录的 `README.md`、当前版本的 `manifest.json`。  
> 用户是玩家，不是整合包开发者；默认用中文、给结论、直接动手，不要反复让用户做技术选择。

---

## 1. 角色与沟通方式

- 用户希望以**玩家**身份体验整合包，不喜欢被要求做大量技术决策。
- 用户说“你来决定”时，直接选一个合理方案并执行，不要反复确认。
- 用户要求安装/修改时，优先完成，再汇报改了什么。
- 涉及删除世界、删除旧版本、公开发布、覆盖存档等不可逆操作，**必须明确确认**。
- 回答用中文；模组名可以保留英文，但要带中文解释。
- 用户偏好：自由探索、逐步变强、不要任务书、不要 Create、不要 AE2、不要魔法模组；喜欢 ProjectE/Avaritia、光影、YSM、女仆、维度探索。
- 用户已明确：**不保留历史版本目录，只保留最新版本**；历史由 Git 记录，用户不需要靠旧版本目录回滚。整理时可以大胆删除没用的旧版本和运行垃圾。
- **日常节奏（用户 2026-12-17 明确）**：日常维护只由玩家游玩时遇到的问题驱动。只做用户报告的那项修复，给最小必要改动和验证；不要主动优化整合包、主动列改进清单或催促发版。
- **发布节奏（用户 2026-12-17 明确）**：只有用户明确说“发布 / 发版 / Release”时才进入发布流程。收到明确指令后，读取并执行 DSH 项目技能 [`aurelune-release`](.dsh/skills/aurelune-release/SKILL.md)。日常修复与推送 `main` 不是发布：不提前改版本号或快照目录名、不推 `v*` 标签、不创建/修改 GitHub Release、不为了发版手动运行工作流。

---

## 2. 目录与事实源

| 用途 | 路径 / 位置 |
|---|---|
| 本地 Git 仓库、整合包库（当前工作区） | `D:\Project\Talyra42\aurelune`（分支 `main`） |
| GitHub 仓库（**Public**） | <https://github.com/Talyra42/aurelune> · SSH `git@github.com:Talyra42/aurelune.git` |
| 管理规范 | `D:\Project\Talyra42\aurelune\README.md`、本文件 |
| 当前整合包 | `D:\Project\Talyra42\aurelune\Aurelune` |
| **唯一保留的版本快照** | `D:\Project\Talyra42\aurelune\Aurelune\0.11.0` |
| 随仓库分发的第三方大文件 | `0.11.0\mods\*.jar`（80 个）、`0.11.0\shaderpacks\*.zip`（1 个）、`0.11.0\tlm_custom_pack\`；已全部纳入 Git |
| 库外临时调试目录 | `%TEMP%\aurelune-mc-debug\<YYYY-MM-DD>-<主题>\` |
| HMCL 与库外实例 | HMCL 3.17.3 安装在 `D:\Game\HMCL`（库外）；2026-12-18 确认玩家活动实例为 `D:\Game\HMCL\.minecraft\versions\Aurelune 0.11.0`（世界 `My World From 1217`），是游玩事实源；实例与世界不进入工作区或 Git。早先 zip 导入验证只在库外隔离的临时 HMCL 中进行并已清理 |
| 旧历史版本 / 旧归档 | 已按用户要求删除（0.1.0–0.10.0、旧好友包、旧维护备份、YSM 运行缓存、上一轮库外归档）；**不要再留存或恢复** |

**事实源优先级：**

1. 若以后存在正在玩的库外 HMCL 实例，它是**游玩事实源**；整合包库的当前快照是**发布事实源**。
2. 当前工作区只有最新快照，没有可玩实例和玩家世界；不能把快照目录当游戏运行目录。活动玩家实例始终在库外 `D:\Game\HMCL\.minecraft\versions\Aurelune 0.11.0`。旧 Linux 的启动/游玩验证不是 Windows 游戏实测；2026-12-17 的 Windows 验证只覆盖库外临时 HMCL 3.17.3 的 zip 导入安装；2026-12-18 的 EMC 验证使用库外临时 Forge 服务器，未打开玩家世界。
3. 有活动实例时：先改库外实例，测试通过后同步到最新快照并提交 Git；不要只改版本目录却让活动实例停在旧状态。没有活动实例时：只改最新快照，并明确说明本次实际验证了什么、没有验证什么，不要把过去或其它系统的验证说成本次 Windows 实测。
4. 只保留最新版本快照，**不要**再按旧流程保留多份历史版本目录、旧 `backups\` 或旧 `releases\` 包。版本升级时先准备好新版并验证，再把旧版目录从工作区移除并提交，让 Git 记录变化。

**世界规则：**

- 世界、世界备份、存档、Xaero 世界数据都不放进工作区或 Git。
- 不要复制 `saves/` 到版本目录、库根目录或任何发布包。
- 2026-12-16 清理时，根目录的 AdvancedBackups `新的世界` 备份被确认为旧 Linux 临时验证环境的测试备份（不是正式玩家存档），已随旧归档删除；当前工作区没有世界。
- 不要删除或覆盖玩家当前世界，除非用户明确要求并确认备份。不要把测试世界的自动备份当整合包内容。

---

## 3. Git 仓库规范

- 本地仓库在 `D:\Project\Talyra42\aurelune`，分支 `main`；远程 `origin` 为 `git@github.com:Talyra42/aurelune.git`，对应 GitHub 仓库 **<https://github.com/Talyra42/aurelune>（Public）**。基线和完整公开内容已推送。
- 日常维护直接 `git add` → `git commit` → `git push origin main`。不要修改已经推送的历史；远程地址可用 `git remote set-url origin git@github.com:Talyra42/aurelune.git` 确认。
- Git **跟踪全部当前工作区文件**：`AGENTS.md`、`README.md`、`NOTICE.md`、`.gitignore`、`.gitattributes`、`.github\`、`.dsh\skills\aurelune-release\SKILL.md`、整合包 README、`Aurelune\cover.jpg`、`Aurelune\social-preview.jpg`、版本说明/metadata、`icon.jpg`、`config\`（不含 YSM 生成缓存）、`tlm_custom_pack\`、**`0.11.0\mods\*.jar`（80 个，约 301 MB）和 `0.11.0\shaderpacks\*.zip`** 等，共约 341 MB。
- Git **只忽略**：YSM 的 `config\yes_steve_model\builtin\` 与 `cache\`（运行生成/缓存）、运行日志/临时/缓存/世界残留，以及 `Aurelune\releases\`、`dist\`、Python 打包缓存等本地发布产物。不要把 `*.jar` 或 `*.zip` 重新加回 `.gitignore` 的忽略范围（发布产物目录 `releases\`、`dist\` 除外）。
- **公开与第三方内容政策（用户 2026-12-16 明确选择）**：仓库为 **Public**，并把当前 0.11.0 的完整内容（包括模组 jar、光影 zip、女仆模型包）纳入 Git；不再以“保持 Private”或“jar 只在本地”为前提。
  - 必须在 `README.md` 和 `NOTICE.md` 保留第三方权利声明：第三方文件归原作者所有、适用各自许可证（含 All Rights Reserved 的项目）；本仓库不主张拥有或再授权它们；是非官方整合包，与 Mojang/Microsoft、Forge、模组作者无隶属关系；商业使用或再次公开分发前需查上游授权；权利人可通过 GitHub Issues 或 @Talyra42 联系更正/移除。
  - 不添加会把第三方内容误标为开源的全仓库 LICENSE（例如 MIT/CC0）；不声称已经获得作者授权；不删除或弱化 `NOTICE.md`。新增第三方内容时同步更新 `MODLIST.txt` / `SHA256SUMS.txt` 与必要的声明；收到权利人请求或 GitHub 通知时先暂停相关分发并处理。
- 不把运行日志、`.hmcl\`、`.minecraft\`、`logs\`、`saves\`、`screenshots\`、测试世界、临时脚本、下载文件提交进库；`.gitignore` 只是防误提交，工作区本身也要干净。
- 正常改动流程：`git status --short` → 只改必要文件 → 验证 → `git add <明确的路径>` → `git commit -m "<中文或 conventional 描述>"`。一次提交只做一件逻辑事情；提交前看 `git diff --stat` 和待提交清单。
- 不要修改已经推送的历史，不要用 `git add -A` 把未确认的内容一起提交。文件很多时先 `git status --short --untracked-files=all` 检查。
- `.gitattributes` 设置 `* -text` 禁止行尾转换，仓库内文件按原始字节保存；不要把文本改成 CRLF 后再提交，制造无意义全文件 diff。
- 用户只在本地维护时也要先提交，确保任何时刻最新工作树 = 最新快照；外部世界实例的同步按第 2 节优先级处理。

---

## 4. 目录整洁与调试规范（强制）

### 4.1 工作区只放什么

- **根目录只允许** `AGENTS.md`、`README.md`、`NOTICE.md`、`.gitignore`、`.gitattributes`、`.git\`（仓库元数据）、仅用于 CI 发布的 `.github\`（`workflows\`、`scripts\` 与 Release 说明模板）、DSH 项目技能 `.dsh\skills\aurelune-release\SKILL.md` 和整合包目录 `Aurelune\`。不得再有 `.hmcl\`、`config\`、`logs\`、`backups\`、`patchouli_books\`、`tlm_custom_pack\`（根目录级）、`patchouli_data.json`、安装日志、压缩包或临时文件；`.dsh\` 里也不要放会话日志、缓存或临时文件。
- **整合包目录只放** `README.md`、`cover.jpg`、`social-preview.jpg` 和**最新一个版本目录**。旧版快照不再保留，旧 `backups\`、`releases\` 旧包已删除；正式发布走 GitHub Releases，由 CI 生成 zip。`releases\` 与 `dist\` 都被 Git 忽略，只放临时产物，不要长期积压旧包。
- **版本快照只放整合包本体**：`mods\`、`config\`、`defaultconfigs\`、`resourcepacks\`、`shaderpacks\`、`tlm_custom_pack\`、`options.txt`、`icon.jpg`、`README.md`、`manifest.json`、`CHANGELOG.md`、`EMC定价说明.md`、`MODLIST.txt`、`SHA256SUMS.txt`。结构要求的空目录可保留（Git 不跟踪空目录）。

### 4.2 不得混进工作区或快照的运行残留

- 启动器与游戏运行数据：`.hmcl\`、`.minecraft\`、`libraries\`、`assets\`、`versions\`、`natives\`、`logs\`、`crash-reports\`、`saves\`、`xaero\`、`screenshots\`、`schematics\`、`patchouli_books\`（运行生成）、`backups\`（mod 自动备份）等。
- 临时/缓存/日志：`*.log`、`*.log.gz`、`*.log.xz`、`*.tmp`、`*.bak`、`*.lock`、`*.lck`、`hs_err_pid*`、`config\spark\tmp\`、安装器日志等。
- **YSM（Yes Steve Model）生成目录**：`config\yes_steve_model\builtin\` 每次启动会被清空重建，`cache\` 是模型缓存；两者都已在 2026-12-16 从 0.11.0 删除，不要从运行实例拷回快照。`config\yes_steve_model\blacklist.txt` 等真正配置保留。
- `.gitignore` 已覆盖常见残留，但**不要因此放行**：工作区里出现就用库外临时目录流程处理，不提交。

### 4.3 调试、验证只在库外进行

- **统一调试目录**：`%TEMP%\aurelune-mc-debug\<YYYY-MM-DD>-<主题>\`（PowerShell 用 `$env:TEMP`；本机即 `C:\Users\Talyra42\AppData\Local\Temp\`）。空间不足用库外同级临时目录，并记录位置，完成后删除。
- 调试/验证实例放在调试目录内的独立 `instance\`，从 `0.11.0` 快照复制再启动；**不得直接以 `Aurelune\0.11.0` 或工作区根目录作为 gameDir**。不要在工作区内创建临时实例或世界。
- 本地测试打包也使用库外临时目录（例如 `python .github\scripts\build_release.py --output-dir %TEMP%\aurelune-mc-debug\<日期>-<主题>\dist`）；不要留下 `dist\`、解压目录或 HMCL 测试实例。导入测试使用库外临时 HMCL 数据目录，且不得触碰玩家现有实例或世界。
- **不要从工作区根目录启动 HMCL / Java**。HMCL 当前目录、本地用户目录 `.hmcl`、gameDir、assets/libraries 都必须在库外；否则 `.hmcl\`、`logs\` 会再次落进整合包库（2026-12-16 清理出的 `.hmcl` 就是这样产生的）。
- 测试只用新建的一次性世界；禁止为了自动验证打开玩家正式世界。测试日志、崩溃报告、截图、备份、spark 临时文件等只留在库外临时目录。
- **调试结束（成功或失败）必须收尾**：停止进程 → 只把必要结论或关键日志片段写入正式文档/回复 → 删除本次 `%TEMP%\aurelune-mc-debug\<日期>-<主题>\` 整个目录。需要长期留存的证据放库外，不要留在工作区或提交 Git。
- 交付前必须复查：`git status --short --untracked-files=all` 只显示本次应改的文档/配置；没有日志、临时目录、测试世界、下载文件或 YSM 缓存。

### 4.4 删除与清理

- 用户已授权“只留最新、删除没用的历史”，所以**可以直删**旧版本快照、过期发布包、旧维护备份和运行垃圾；删前核对绝对路径，确认不涉及当前 0.11.0 快照的必要内容、玩家世界或库外正式实例。
- 任何涉及**玩家世界/正式存档**的删除或覆盖，仍需用户明确确认并先备份。
- 清理时保留有用本体：`tlm_custom_pack\`（女仆模型包）和 `config\yes_steve_model\blacklist.txt` 等真正配置不是缓存，不要误删。
- 不再建立长期库外归档；确需临时留档的放 `%TEMP%`，完成后清理。旧归档已在 2026-12-16 删除。

---

## 5. 当前整合包状态

- 名称：**Aurelune — Endless Odyssey**（Aure = 金，Lune = 月；2026-12-16 启用英文名与全新封面）
- 版本：**0.11.0**（工作区唯一版本快照）
- 发布：GitHub Release `v0.11.0`；CI 生成并附加 `Aurelune-0.11.0.zip` 与 `Aurelune-0.11.0.zip.sha256`。zip 采用自包含 CurseForge 格式（根目录 `manifest.json` + `overrides/`），可拖入 HMCL 3.17.3 直接安装。
- 维护模式（2026-12-17 起）：玩家问题驱动日常修复；只有用户明确要求发布时才执行项目技能 `aurelune-release`（`.dsh\skills\aurelune-release\SKILL.md`）。日常修复先累积在 `main`，不自动升版本或发 Release。
- Minecraft：**1.20.1**
- 加载器：**Forge 47.4.29**
- Java：21
- 模组数：**80 个独立 jar**（2026-12-18 新增 AutoEMC 2.0.1、移除 Sophisticated Storage）
- 光影：**Oculus + Embeddium + Complementary Reimagined r5.10.1**
- 封面：`Aurelune\cover.jpg`（1600×900）；HMCL 图标：`Aurelune\0.11.0\icon.jpg`（1024×1024）
- 世界：不预置；2026-12-18 确认玩家在库外活动实例 `D:\Game\HMCL\.minecraft\versions\Aurelune 0.11.0` 游玩（世界 `My World From 1217`）。同日晚玩家表示旧世界无所谓、计划开新世界。活动和存档始终在库外，不进入工作区或 Git
- 2026-12-16 仓库由 `D:\Data\MC Modpacks` 迁至 `D:\Project\Talyra42\aurelune`，旧路径停用；只更新路径与本机环境说明，版本内容未变
- 2026-12-16 做了 Windows 文件整理、旧版本精简、更名换封面与 Git 初始化：未改模组、玩法配置或版本号；删除了 0.1.0–0.10.0、旧好友包、旧维护备份、YSM 运行缓存与旧归档。Paxi 默认数据包同步改名为 `aurelune_defaults`（命名空间 `aurelune`），游戏规则内容不变。
- 2026-12-17 发布打包验证：`.github/scripts/build_release.py` 生成的自包含 zip 在库外隔离的 HMCL 3.17.3 中通过本地导入入口安装成功，默认实例名 `Aurelune 0.11.0`；HMCL 下载并装好 Minecraft 1.20.1、Forge 1.20.1-47.4.29，安装的 80 个模组、147 个配置文件、光影包、女仆模型和 `options.txt` 等均与快照逐字节一致。此次只验证了**安装**，没有启动游戏，也没有触碰用户原 HMCL 目录或任何存档；临时测试目录（含启动器配置、下载缓存和测试实例）已清理。
- 2026-12-18 EMC 改为全自动定价（未改版本号）：按玩家明确要求，全部手工 EMC 价格表已移除，由 AutoEMC 2.0.1 的默认配方推算 + 回退接管。最初在 81 模组环境从空 `custom_emc.json` 实测：扫描 3,478 个物品，生成 1,219 条，重启注册 3,801 条，122 条 `EMC Exploit` 警告；该轮数字已被下面移除精妙存储后的重算取代。
- 2026-12-18 移除精妙存储（未改版本号；独立模组 jar 81 → 80）：按玩家要求移除 Sophisticated Storage 1.5.29.2277，保留 Sophisticated Backpacks 与必需前置 Sophisticated Core；删除精妙存储专属配置并精简核心 `enabledItems`。清空 AutoEMC 生成状态与 `custom_emc.json` 后在 80 模组环境重算：AutoEMC 扫描 3,333 个物品，2,154 已有 ProjectE EMC、1,179 缺价并全部补齐（`unresolvedNormalItems = 0`）；重启后 ProjectE 实际注册 3,574 条 EMC，日志有 128 条 `EMC Exploit` 警告（玩家接受默认回退的已知副作用）。自动生成的价格写在 `config/ProjectE/custom_emc.json`（1,179 条，自动生成、不是手工表），归属状态在 `config/autoemc/generated_entries.json`，扫描状态 `recipe_solve_state.json`，默认设置 `config/autoemc-common.toml`；**不要手工编辑 `custom_emc.json`**。旧手工箱/桶/鞘翅/村民价已被自动结果取代（如村民 32、鞘翅 580 EMC）。当天的旧清理与手工补价记录已被全自动方案取代。

设计原则：

- ProjectE + Avaritia 长期成长
- 村民 EMC：由 AutoEMC 自动定价（服务器实测 32 EMC）；所有职业、等级和交易同价，可买入或出售
- 物品 EMC：全部由 AutoEMC 2.0.1 自动定价，不保留手工价格表；清空 AutoEMC 状态与 `custom_emc.json` 后实测 1,179 条自动生成、ProjectE 注册 3,574 条，覆盖全部 3,333 个物品与全部方块。矿石方块、Boss 奖励、创造/调试物品、刷怪蛋、低 EMC 的台阶/玻璃板等都由默认自动回退定价（玩家明确接受）
- EMC 自动结果的副作用：`EMC Exploit` 日志警告 128 条；玩家接受“全部自动定价”优先于消除套利和保留探索奖励例外。如需调整请改 AutoEMC 配置或 `/autoemc rescan`，不要手工改 `custom_emc.json`
- 自由探索，无任务书
- 物品收藏：Favorite Items 的标记跟随物品移动，减少误丢、误快速转移和误使用
- 中键整理：Client Sort 使用 Favorite Items 的已加载兼容层，收藏物品在整理时保持原位
- 鼠标批量操作：Mouse Tweaks 负责滚轮转移、同类物品批量和拖拽分配；不再保留 Inventory Essentials
- 鞘翅 EMC：`minecraft:elytra` 由 AutoEMC 自动定价（服务器实测 580 EMC），可购买和出售
- 无 Create、无 AE2、无魔法模组
- 存储：汤姆的简易存储；随身携带：精妙背包（必需前置精妙核心；不再安装精妙存储）
- 自动合成：Crafting Automat
- 物品物流：Pretty Pipes（模块化物品管道，适合随蓝图保存）
- 建筑蓝图：Portable Blueprints（跨存档导出/导入，按材料消耗）
- 世界默认规则：Paxi 自动加载数据包，启用跨存档蓝图与 NBT 方块数据复制
- 世界：Terralith + Incendium + Nullscape
- 维度：Blue Skies、暮色森林、地下花园
- 视觉：YSM、3D Skin Layers、女仆、光影

---

## 6. 模组/加载器规则

- 只使用 **Forge 1.20.1** 兼容模组。
- 添加模组前检查：
  - `META-INF/mods.toml` 存在（Forge）
  - 不是 Fabric-only；多加载器 jar 可以，但要有 Forge 元数据
  - 依赖齐全（Balm、Titanium、Sophisticated Core、YUNG's API 等）
- 不要把 Fabric/NeoForge 专用 jar 放进 Forge 实例。
- 新增模组后必须：
  1. 启动到主菜单（用库外临时实例）
  2. 检查验证实例的 `logs/latest.log` 无致命错误，检查完不要把日志留在快照里
  3. 确认模组数量变化
  4. 最好进一次新建的一次性世界；不打开玩家世界
  5. 同步更新 `MODLIST.txt`、`SHA256SUMS.txt`、`manifest.json`（必要时）
- 不随意加回 Create、AE2、Ars Nouveau、Botania、Blood Magic、EvilCraft、ElementalCraft、Draconic Evolution、Blue Skies 以外的旧魔法模组；用户明确不需要。

### 已确认的替代选择

- **Zoomify 没有 Forge 1.20.1**；用 **Just Zoom**，缩放键 `C`。
- **AE2 不喜欢**；用 **汤姆的简易存储 + Crafting Automat + 精妙背包**；精妙存储已按玩家要求移除，不要自动加回。
- **Create 不喜欢**；不要重新加入，除非用户明确要求。

---

## 7. 当前键位

| 功能 | 按键 |
|---|---|
| 缩放 | `C` |
| Favorite Items 收藏 / 取消收藏 | `左 Alt + 左键` |
| 中键整理 | 鼠标中键 |
| 精妙背包 | `B` |
| 汤姆存储终端 | `Ctrl+B` |
| 背包交互 | `I` |
| Easy Villagers 抱起村民 | `H` |
| Easy Villagers 刷新交易 | `J` |
| Oculus 切换光影 | `K` |
| 区块加载器 | `O` |
| JEI 查看用途 | `U` |
| Xaero 路径点列表 | `Ctrl+U` |
| Xaero 地图 | `M` |
| Xaero 小地图设置 | `Y` |
| Xaero 世界地图设置 | `Ctrl+Y` |
| 新建路径点 | `N` |
| ProjectE 额外功能 | `Z` |
| ProjectE 靴子切换 | `X` |
| ProjectE 头盔切换 | `Shift+X` |
| ProjectE 充能 | `V` |
| 女仆下坐骑 | `;` |
| Open Parties 主菜单 | `'` |
| Open Parties 队伍 | `G` |
| 连锁挖矿 | 按住 `` ` `` |

上下文冲突：

- `R`：JEI 查看配方 / ProjectE 发射
- `X`：ProjectE 靴子 / 女仆聊天
- 鼠标左右键、Shift、A 等与 JEI/背包的重复是界面上下文按键，通常不用改。

---

## 8. HUD 配置

- Xaero 小地图：**右上角**
- YSM 模型：**左上角**
- Jade 方块说明：**顶部中间**
- The One Probe：**关闭**（避免和 Jade 重复）

相关文件：

- `config/xaerohud.txt`
- `config/jade/jade.json`
- `config/theoneprobe-client.toml`
- `config/oculus.properties`

---

## 9. HMCL 与 Windows 注意事项

- 必须使用**版本隔离**，运行目录指向版本文件夹；运行目录、HMCL 本地目录和存档都在整合包库之外。
- 如果启动后看不到模组，先检查 HMCL 日志里的：
  - `--gameDir` 是否错误指向 `.minecraft` 根目录或整合包库目录
  - `Filesystem structure of: .minecraft/mods` 是否为空
- 如果 Forge 报 `Failed to initialize graphics window` 或“trouble handing off the window”，检查 `config/fml.toml`。0.11.0 快照沿用 `earlyWindowControl = false`；这是旧 Linux/NVIDIA 环境的实测设置，Windows 上遇到问题先看实际日志再调整。
- 修复隔离的常见方式：在 HMCL 版本设置里把运行目录设为“版本文件夹/版本隔离”，或参照旧实例的实例级游戏设置复制到新实例（以当前 HMCL 界面与实际配置位置为准）。
- **不要把模组放到 `.minecraft/mods` 根目录**，会污染其他实例。
- **不要把 HMCL 或 `.hmcl` 的当前目录设成 `D:\Project\Talyra42\aurelune`**；发现库根目录出现 `.hmcl\` 或 `logs\`，先关闭启动器，再按第 4 节清理并修正启动目录。
- 2026-12-16 用户安装了 HMCL 3.17.3（`D:\Game\HMCL`，库外），并自行导入 0.11.0。2026-12-18 确认活动实例为 `D:\Game\HMCL\.minecraft\versions\Aurelune 0.11.0`、世界 `My World From 1217`（均不进入工作区或 Git）；此前发布 zip 的导入安装验证是在库外隔离的临时 HMCL 3.17.3 中完成的，测试目录已清理。导入和游玩应保持版本隔离，不要触碰玩家世界。
- Java 需求为 21；2026-12-16 迁移时 HMCL 只缓存了 Oracle JDK 17.0.12，本机未发现 Java 21。启动前需要让 HMCL 使用 Java 21，不要照抄旧 Linux 的 `/home/...` 路径。

---

## 10. 版本与发布

- 版本号：`MAJOR.MINOR.PATCH`
- 当前已发布 `0.11.0`；加模组/改玩法应升 `MINOR`；只修配置/键位/文档等升 `PATCH`；不兼容大改才升 `MAJOR`。
- **分批发布、用户决定节奏**：日常只修玩家报告的问题，修复先累积到 `main`；**日常阶段不改版本号、不重命名快照目录、不打标签、不创建/更新 Release、不运行发布用途的工作流**。未发布的 `main` 暂时沿用上次已发布版本号和目录名（如 `0.11.0`）是正常状态。`main` 普通提交不会触发 Release。
- **收到用户明确的发布指令后**，先读取并执行 DSH 项目技能 [`aurelune-release`](.dsh/skills/aurelune-release/SKILL.md)。由它按“上次 Release 标签以来的整批改动”统一定版本（用户指定版本号时以用户为准，仍须高于已发布版本），更新 `manifest.json` 的 `version`、把唯一快照目录重命名为新版本、同步 CHANGELOG/README/AGENTS 等现行文档并提交，再推送 `main` 与 `v<version>` 标签、等待 CI 并验收 Release 附件。不要在用户没有明确发版时自动执行这些步骤。
- **只保留最新版本目录**：发版时用重命名（不复制旧目录）到新版本目录并确保内容完整，验证通过后工作区只留新版；Git 记录变化，不再保留旧版本目录作为本地回退。
- 发版时版本变更同步更新：
  - `manifest.json`
  - `CHANGELOG.md`
  - 版本目录 `README.md`
  - `MODLIST.txt`、`SHA256SUMS.txt`（有增删或替换模组时按实际 `mods\` 重新生成，不能沿用旧版；发版脚本每次校验）
  - 版本目录名（以及以后存在的库外实例名）
- 根 `README.md`、本文件等里的当前版本路径、状态与链接；`.github/release-notes.md` 里的事实（模组数量等由脚本占位符自动填充）如已过时也一并更新。只改历史记录里旧版本字样时不要误改。只做文件整理、不改发布内容的维护不额外升版本号；不要保留多余说明文件或归档。
- 正式发布统一走 GitHub Releases：先把最终发布提交推送到 `main`，再推送版本标签 `vX.Y.Z`（必须与 `manifest.json` 的 `version` 完全一致）。`.github/workflows/release.yml` 会执行 `.github/scripts/build_release.py`，校验快照版本、模组数量、`MODLIST.txt`、`SHA256SUMS.txt` 和产物内容后，生成 `Aurelune-X.Y.Z.zip` 与 `Aurelune-X.Y.Z.zip.sha256` 并自动发布。在 Actions 页面手动运行（`workflow_dispatch`）只上传试用的 workflow artifact，不创建 Release。
- 整合包 zip 使用 CurseForge 清单格式：根目录 `manifest.json` 指定 Minecraft 版本、`forge-<版本>` 加载器和 `overrides/`，`files` 为空，所有模组、光影、女仆模型、配置与键位都在 `overrides/` 内，不依赖启动器联网下载模组。**不要把仓库快照的 `manifest.json`、`SHA256SUMS.txt` 或运行残留放进 `overrides/`**：HMCL 会在实例根目录写入自己的 CurseForge `manifest.json`。玩家侧的安装说明要以实际 Release 验证为准；目前只实测了 HMCL 3.17.3，其他启动器和系统未验证。
- 发布后从 Releases 页面核对附件名称、大小和 SHA-256；必要时用库外临时 HMCL 导入验证，结束清理。已发布版本的 zip 与 tag 不原地替换：内容或打包格式有变就升版本并推送新 tag。`Aurelune\releases\` 与 `dist\` 只放临时产物，不提交进 Git，不长期保留旧包。
- 旧 0.1.0 好友包已随旧版本删除，不再保留；单独好友包流程停用，新的安装包统一通过 GitHub Release 获取。
- 仓库已 Public；每次更新前确认 `README.md` / [NOTICE.md](NOTICE.md) 的第三方权利声明仍准确并同步更新 `MODLIST.txt`、`SHA256SUMS.txt`。不要添加会把第三方内容误标为开源的全仓库 LICENSE。
- 如收到版权方/模组作者要求更正署名或移除文件，先暂停相关分发并处理该请求；保留处理记录。

---

## 11. 已知无害警告

启动日志可能出现，不等于崩溃：

- MrCrayfish 更新 JSON 解析失败
- Oculus / Embeddium mixin taint
- Avaritia 朝向模型变体
- Ore Excavation 中文语言文件格式
- Traveler's Titles 声音注册 ID 顺序
- Complementary 对 Terralith 新群系的未知 uniform
- Open Parties 可选 party/permission 系统未注册
- AutoEMC 2.0.1 默认回退导致的 128 条 `EMC Exploit` 日志警告（玩家明确接受“全部自动定价”的取值）

---

## 12. 推荐工作流

1. 读 `README.md`、本文件和最新版本文档；先看 `git status --short` 确认工作树干净。
2. 确认用户要改的是库外活动实例还是当前快照；2026-12-18 起有库外活动实例 `D:\Game\HMCL\.minecraft\versions\Aurelune 0.11.0`，玩法修复先改活动实例，测试后同步快照并提交；测试不得打开玩家世界，也不要声称做过实际没做的 Windows 客户端实测（已确认的验证范围见第 5 节）。
3. 修改直接针对最新快照（`0.11.0`）或先在库外临时实例验证；需要启动测试时复制到 `%TEMP%\aurelune-mc-debug\YYYY-MM-DD-主题\instance\`，只用新建一次性世界。
4. 做最小必要改动，不做无关格式化；不改 jar 二进制。当前快照的模组 jar、光影 zip、女仆模型包已按 Public 仓库政策纳入 Git；新增/替换第三方内容时同步更新清单、校验与 NOTICE 说明。
5. 同步更新与本次修复有关的文档和元数据（新增/替换模组时含 `manifest.json.mod_count`、`MODLIST.txt`、`SHA256SUMS.txt`、`NOTICE.md` 等）；**日常先不改最终版本号、快照目录名，不发版**；这些统一在用户明确发版时由 `aurelune-release` 技能处理。
6. 验证：重新计算并比对 `mods\` 的 SHA-256、MODLIST、`manifest.json`；检查没有任何运行残留/缓存；清理临时调试目录。
7. `git diff --stat` / `git status --short --untracked-files=all` 复核；`git add` 只暂存应改文件，提交清晰说明。若升级版本，确保旧版本目录已从工作区移除。
8. 提交后推送到 GitHub（`origin main`，仓库 `aurelune` 为 Public）。日常修复到此为止，不自动发版。**只有用户明确说发布时**才读取并执行 `.dsh\skills\aurelune-release\SKILL.md`：它负责版本定级与快照/文档同步、推 `vX.Y.Z` 标签、等待 Actions 成功并核对 GitHub Release 附件。不提交 `Aurelune/releases/`、`dist/` 或本地测试 zip。
