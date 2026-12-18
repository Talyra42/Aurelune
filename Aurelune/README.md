# Aurelune — Endless Odyssey

![Aurelune — Endless Odyssey 封面](cover.jpg)

> 维护约定见 [AGENTS.md](../AGENTS.md)。

> 一个以 **ProjectE + Avaritia** 为核心的自由探索整合包。  
> 没有任务书，没有 Create，没有 AE2；目标是长期生存、探索世界、逐步变强。
>
> 名字取自 **Aure（金）** 与 **Lune（月）**：金月升起，远征无尽。

- 当前版本：**0.11.0**
- Minecraft：**1.20.1**
- 加载器：**Forge 47.4.29**
- Java：**21**
- 模组：**80 个独立 jar**
- 光影：**Oculus + Embeddium + Complementary Reimagined r5.10.1**

> **Windows 工作区状态（2026-12-18）**：工作区只保存整合包库；玩家在库外活动实例 `D:\Game\HMCL\.minecraft\versions\Aurelune 0.11.0` 游玩，实例和存档不进入仓库。2026-12-17 已在库外隔离的 HMCL 3.17.3 中验证导入发布脚本生成的 zip；2026-12-18 的 EMC 全自动定价在库外临时 Forge 服务器验证，未打开玩家世界。旧 `/mnt/...` 路径已失效。目录整洁与库外调试规则见 [AGENTS.md](../AGENTS.md)。
>
> **Git**：本地仓库位于工作区根目录，GitHub 仓库为 [Talyra42/aurelune](https://github.com/Talyra42/aurelune)（**Public**）。工作区只保留 `0.11.0` 这一份最新快照；旧版本、旧好友包和手工备份已删除，之后的改动由 Git 记录。当前快照已完整纳入 Git（含模组 jar、光影 zip 与女仆模型包）；第三方版权与许可见 [NOTICE.md](../NOTICE.md)。

## 版本目录

- 版本文件：`0.11.0/`
- 当前只保留这一份最新快照；`0.1.0`–`0.10.0` 历史版本已按用户要求删除，历史由 Git 记录
- 版本说明：`0.11.0/README.md`
- 机器可读信息：`0.11.0/manifest.json`
- 变更记录：`0.11.0/CHANGELOG.md`

## 设计原则

- **自由探索**：不做主线任务，不强制进度。
- **长期成长**：ProjectE EMC + Avaritia 终局。
- **EMC 完全自动定价**：2026-12-18 起移除全部手工价格表，由 AutoEMC 2.0.1 扫描全部物品并自动补全 ProjectE 缺少的价格。移除精妙存储后在 80 模组环境清空状态重算，库外临时服务器实测注册 3,574 条 EMC、覆盖 3,333 个注册物品与全部方块。默认回退会为矿石、Boss 奖励、创造/调试物品、刷怪蛋及低值方块自动定价；规则与接受的副作用见 `0.11.0/EMC定价说明.md`。
- **村民也可换成成长资源**：村民物品也由 AutoEMC 自动定价（测试值 32 EMC）；所有职业、等级和交易同价，可购买或出售。
- **低摩擦自动化**：Crafting Automat 自动合成；汤姆的简易存储。随身携带使用精妙背包，精妙存储已按玩家要求移除。
- **贵重物品可收藏**：Favorite Items 的标记会跟随物品移动，减少误丢和误快速转移；Client Sort 中键整理会保留收藏物品的位置。
- **鼠标批量操作集中在 Mouse Tweaks**：滚轮转移、同类物品批量和拖拽分配由它负责，不再保留重复的 Inventory Essentials。
- **鞘翅可以兑换**：鞘翅由 AutoEMC 自动定价（测试值 580 EMC），可用 EMC 购买或出售。
- **视觉优先**：光影、YSM、3D 皮肤、女仆、维度标题、落叶。
- **不塞无关科技**：无 Create、无 AE2、无魔法模组。

## 主要模组

### 成长

- ProjectE
- AvaritiaNeo
- ProjectE Integration
- AutoEMC 2.0.1（自动补齐 EMC 价格）

### 生存与刷怪

- Easy Villagers
- Mob Grinding Utils
- AppleSkin

### 存储与自动化

- Sophisticated Backpacks（精妙背包；必需前置 Sophisticated Core 精妙核心保留）
- Tom's Simple Storage
- Crafting Automat
- Pretty Pipes
- Pretty Pipes 速查：管道会自动连接；在来源旁管道装入抽取模块，空手右键可配置方向，目标容器无需接收模块。完整步骤见 `0.11.0/README.md`
- Functional Storage
- Chunk Loaders

### 建筑蓝图

- Portable Blueprints 本地 NBT 修补版
- 扫描建筑并在平板中保存蓝图、查看材料清单和重复摆放
- 蓝图可导出、导入，在不同存档间使用
- 生存模式按实际摆放从背包或绑定容器消耗材料，并可选择使用 ProjectE EMC
- Paxi 自动加载默认规则；新世界无需玩家输入跨存档或 NBT 命令
- 方块实体的配置、村民记录和容器内容随蓝图保存；走动的世界实体仍需单独处理

### 世界与维度

- Terralith
- Incendium
- Nullscape
- When Dungeons Arise
- Towns and Towers
- Structory
- YUNG's Better Nether Fortresses
- YUNG's Better End Island
- Blue Skies
- Twilight Forest
- The Undergarden

### 视觉与体验

- Oculus
- Embeddium
- Complementary Reimagined
- YSM
- 3D Skin Layers
- Touhou Little Maid
- Just Zoom
- Favorite Items
- Client Sort
- Sound Physics Remastered
- Traveler's Titles
- Falling Leaves
- BetterF3

### 管理/QoL

- Catalogue
- Configured
- Controlling
- Searchables
- Clumps
- Crafting Tweaks
- Toast Control
- JEI / Jade
- Xaero Minimap / World Map
- Waystones
- Open Parties and Claims
- Advanced Backups
- Mouse Tweaks
- ModernFix / FerriteCore
- Entity Culling / Chunky / Spark

## 键位速查

| 功能 | 按键 |
|---|---|
| 缩放 | `C` |
| 收藏 / 取消收藏物品 | `左 Alt + 左键` |
| 中键整理（保留收藏位） | 鼠标中键 |
| 精妙背包 | `B` |
| 汤姆存储终端 | `Ctrl+B` |
| 背包交互 | `I` |
| Easy Villagers 抱起村民 | `H` |
| Easy Villagers 刷新交易 | `J` |
| Oculus 切换光影 | `K` |
| 区块加载器界面 | `O` |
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
| 蓝图原点微调 | 方向键（仅手持蓝图时生效） |

> `R` 同时用于 JEI 查看配方和 ProjectE 发射，属于上下文按键；`X` 同时用于 ProjectE 靴子和女仆聊天，也属于上下文按键。

## 界面位置

- Xaero 小地图：右上角
- YSM 模型：左上角
- Jade 方块说明：顶部中间
- The One Probe：已关闭（避免重复）

## 已知无害警告

- Forge 更新检查对 MrCrayfish 更新 JSON 的解析警告
- Oculus / Embeddium 的 mixin taint 警告
- Avaritia 的 `facing=up/down` 模型警告
- Ore Excavation 中文语言文件格式警告
- Traveler's Titles 的声音注册 ID 顺序警告
- Complementary 对 Terralith 新群系的未知 uniform 警告

## 下载与安装

旧的 0.1.0 好友包和单独的好友包流程已停用并删除。现在统一从 [GitHub Releases](https://github.com/Talyra42/aurelune/releases) 下载 CI 打包好的 `Aurelune-0.11.0.zip`：不用解压，直接拖进 HMCL 即可按包内清单创建实例。步骤见根目录 [README](../README.md) 和版本说明 [0.11.0/README.md](0.11.0/README.md#下载与安装推荐)。

- 正式包由 CI 从当前快照生成，只含整合包本体，不含世界、Xaero 路径点、个人数据或玩家自定义模型。
- 发布包 ZIP 不提交进 Git；第三方内容随包分发时仍适用各自的许可证，不能因为放进 Release 就视为开源或已获作者授权。

## 第三方内容与许可

本仓库是公开的非官方整合包库，与 Mojang/Microsoft、Forge 或任何模组作者无隶属关系；Minecraft 及相关商标归各自所有者。

- 仓库包含的 `mods/*.jar`、光影 zip、`tlm_custom_pack` 模型包以及模组配置等第三方内容，版权归各原作者所有，适用各自许可证。YSM、Favorite Items、AvaritiaNeo、Blue Skies、精妙背包 / 精妙核心等为 All Rights Reserved。
- 文件出现在本仓库不代表它已转为开源，也不代表作者认可或赞助本整合包；本仓库不主张拥有这些文件，也不对其授予超出原许可证的权利。
- 用于商业用途、再次分发或公开分支前，请向对应作者/项目确认授权。权利人如对收录或署名有异议，请通过 [Issues](https://github.com/Talyra42/aurelune/issues) 或 [@Talyra42](https://github.com/Talyra42) 联系，我们会更正或移除相关文件。

完整中英文声明：[NOTICE.md](../NOTICE.md)。

## 安装要点

- HMCL、游戏本体、libraries、assets 和存档都放在整合包库之外；当前 Windows 工作区没有可直接游玩的 HMCL 实例。玩家可以直接把 Release zip 拖入自己的 HMCL 安装；维护者手动同步才按下面步骤。
- HMCL 实例名：`Aurelune 0.11.0`；Minecraft 1.20.1、Forge 47.4.29、Windows 版 Java 21。
- **必须开启版本隔离**，运行目录（gameDir）指向库外实例版本文件夹；不要指向 `.minecraft` 根目录、整合包库根目录或任何版本快照目录。
- 不要把 `mods/` 放到 `.minecraft/mods` 根目录。
- 世界由玩家在库外 HMCL 实例中创建和管理；本整合包目录不保存世界。
- 不要从工作区根目录启动 HMCL，否则 `.hmcl`、`logs` 等运行残留会落进整合包库。调试/验证请把 `0.11.0` 快照复制到 `%TEMP%\aurelune-mc-debug\...` 的临时实例，结束后清理；规则见根目录 `AGENTS.md` 第 4 节。
