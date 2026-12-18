# Changelog

> 2026-12-18（最新）：按玩家要求移除精妙存储（Sophisticated Storage，模组 81 → 80；未改版本号），保留精妙背包 Sophisticated Backpacks 和必需前置 Sophisticated Core。删除精妙存储专属的通用/客户端配置，从 Sophisticated Core 的 `enabledItems` 中移除 143 条存储条目（保留 73 条背包/核心条目）。同步 MODLIST、SHA256SUMS、manifest、NOTICE、README 与校验。随后在库外临时 Forge 服务器清空 AutoEMC 状态、从空白 `custom_emc.json` 重算 EMC：扫描 3,333 个物品，2,154 已有 ProjectE EMC、1,179 缺价并全部补齐（`unresolvedNormalItems = 0`）；重启后 ProjectE 注册 **3,574 条**，日志 128 条 `EMC Exploit` 警告；AutoEMC 跳过重复扫描。自动生成的 1,179 条写入 `config/ProjectE/custom_emc.json`，已删存储物品的条目无残留。测试使用库外临时服务器的超平坦新世界，未打开玩家世界，未做 Windows 客户端实测；玩家计划开新世界，未发版。详情见 [EMC定价说明](EMC定价说明.md)。
>
> 2026-12-18（历史：81 模组时的结果，已被上方 80 模组重算取代）：按玩家明确要求，EMC 改为**完全自动定价**——安装 AutoEMC 2.0.1（模组数 80 → 81），清空全部手工价格表，由 AutoEMC 的默认配方推算 + 回退自动补齐。库外临时 Forge 服务器从空 `custom_emc.json` 实测：ProjectE 自身注册 2,531 条；AutoEMC 扫描 3,478 个物品，2,259 已定价、1,219 缺价并全部写入；重启后 ProjectE 注册 **3,801 条**，覆盖全部 3,478 个物品与全部方块物品，日志有 122 条 `EMC Exploit` 警告（玩家接受默认回退的副作用）。自动生成的 1,219 条写在 `config/ProjectE/custom_emc.json`（自动输出，不是手工表），AutoEMC 状态在 `config/autoemc/`。旧手工价全部被自动结果取代（如村民 32、鞘翅 580、铜箱子 8 EMC）。同日较早的清理与手工补价记录已被本方案取代。详情见 [EMC定价说明](EMC定价说明.md)。
>
> 2026-12-18（已被取代的较早记录）：EMC 清理（未改版本号）。修复精妙存储各级箱子、木桶没有 EMC 的问题：为不带 NBT 的普通 `sophisticatedstorage:chest`（69）和 `barrel`（61）补上基础价后，铜箱子自动得到 1,093 EMC，铁/金/钻石/下界合金箱子及同级木桶也由配方自动算出（箱子 2,117 / 18,501 / 84,037 / 141,381）。同时清理 0.7.0 留下的手工 EMC 冲突：删除 107 条旧手工值、新增上面 2 条，手工条目 364 → 259，实际注册 3,183 → 3,159 条；27 个原先偏低的手工价恢复为配方价。36 个价值不足 1 EMC 或依赖无价原料的手工补价被移除（29 种台阶、4 种玻璃板、深板岩卵石、粗粒深土、螺旋砖），不再能卖给 ProjectE；普通玻璃板 0.7.1 的 1 EMC 补价因此取消。日志中由手工定价造成的 100 条配方冲突警告全部消失。同日补充：为不带 NBT 的 `limited_barrel_1..4` 补入基础价 65 / 61 / 57 / 53，ProjectE 自动算出全部 20 个铜/铁/金/钻石/下界合金有限木桶（如铜有限木桶 I 1,089 EMC），实际注册 +24 条。当前手工 **263 条**、实际注册 **3,183 条**，与清理前同数但内容不同。另在库外临时服务器试装过 AutoEMC 2.0.1（随后按玩家要求正式安装启用，见本文件最上方最新的 2026-12-18 记录）。详情见 [EMC定价说明](EMC定价说明.md)。
>
> 2026-12-17：发布方式改为 GitHub Release + CI 打包。推送 `v0.11.0` 标签后，GitHub Actions 会校验快照并生成 `Aurelune-0.11.0.zip`（自包含 CurseForge 格式，可直接拖入 HMCL 安装）和 `.zip.sha256` 校验文件。发布的 zip 已在库外隔离的 HMCL 3.17.3 中实际导入安装成功（只验证安装，没有启动游戏）。模组、玩法配置、版本号均未改变；同时清理了 Inventory Essentials 移除后遗留的空配置目录，并修正 Favorite Items 的许可说明。安装步骤见 README。日常修复先累积在 `main`，只有用户明确要求发布时才更新版本号并发版。

> 2026-12-16：整合包更名为 **Aurelune — Endless Odyssey**，启用全新封面与 HMCL 图标；Paxi 默认数据包同步更名为 `aurelune_defaults`（命名空间 `aurelune`，规则内容不变）。版本号仍为 0.11.0，模组与玩法配置未改；旧的 0.1.0–0.10.0 版本目录、旧好友包与旧维护备份已删除。

## 0.11.0 — 2026-12-15

收藏整理兼容修复版。

### 根因与修复

- Favorite Items 4.0.0 的 Forge jar 内含 Inventory Sorter 兼容代码，但发布清单 `META-INF/MANIFEST.MF` 的 `MixinConfigs` 没有列出 `favoriteitems.mixins.inventorysorter.json`，该兼容层从未加载
- 检查 Favorite Items 3.1.0 和 3.0.0 后确认旧版同样缺少该加载项
- 移除 Inventory Sorter 23.0.11
- 加入 Client Sort 3.82.2+1.20.1；Favorite Items 的发布清单会实际加载 `favoriteitems.mixins.clientsort.json`
- Client Sort 默认使用鼠标中键整理，收藏物品保持原位，其余格子正常排序
- Client Sort 所需的 Cloth Config 11+ 已在整合包内，不增加额外前置
- Mouse Tweaks 继续独占滚轮、拖拽和同类物品批量操作
- **2026-12-15 玩家实测通过**：Favorite Items 单独收藏物品后，用鼠标中键进行 Client Sort 整理，收藏标记仍保留在物品上

### 实例

- HMCL 实例从 `Aurelune 0.10.0` 原地更名为 `Aurelune 0.11.0`
- 模组文件保持 80 个；Live World、收藏记录和鞘翅 EMC 继续沿用
- 保留 0.10.0 快照作为回退

## 0.10.0 — 2026-12-15

鼠标操作去重版。

### 清理重复模组

- 完整移除 Inventory Essentials 1.20.1-8.2.19
- Inventory Essentials 的 Ctrl/Shift 快捷操作与已安装的 Mouse Tweaks 功能重叠，继续保留只会维持两套输入监听
- Mouse Tweaks 2.25.1 保持全部原有模块：拖拽分配、滚轮转移、同类物品批量和批量转移
- Inventory Sorter 23.0.11 继续单独负责鼠标中键整理，并由 Favorite Items 原生兼容层保留收藏位
- Inventory Sorter 的滚轮移动模块保持关闭，避免与 Mouse Tweaks 的滚轮操作重复
- 删除 Inventory Essentials 配置和三个键位记录

### 实例

- HMCL 实例从 `Aurelune 0.9.0` 原地更名为 `Aurelune 0.10.0`
- Live World、Favorite Items 收藏和鞘翅 EMC 全部沿用
- 模组文件从 81 个降到 80 个；保留 0.9.0 快照作为回退

## 0.9.0 — 2026-12-15

收藏物品与中键整理兼容版。

### 整理兼容

- 新增 Inventory Sorter Forge 1.20.1 23.0.11
- 使用 CurseForge 官方文件 `inventorysorter-1.20.1-23.0.11.jar`（文件 ID 7188685）
- 文件 SHA-256：`987bfb57aaaad23189c9747cb7177b8b20208f5fa1f23a09e442ed7711136263`
- Favorite Items 自带 Inventory Sorter 专用兼容层；整理时收藏物品保持原位，其他物品正常排序
- 取消 Inventory Essentials 的中键整理键，保留其 Ctrl、Shift 等转移功能，避免一次点击被两个整理器处理
- 关闭 Inventory Sorter 的滚轮逐件移动模块，只保留中键整理行为
- 根因是原 Inventory Essentials 整理器直接按槽位搬运，不在 Favorite Items 已适配的整理器列表中

### 实例

- HMCL 实例从 `Aurelune 0.8.1` 原地更名为 `Aurelune 0.9.0`
- 现有 Live World、Favorite Items 收藏、鞘翅 EMC 和其他存档继续沿用
- 模组文件从 80 个增至 81 个；保留 0.8.1 快照作为回退

## 0.8.1 — 2026-12-15

鞘翅 EMC 补价版。

### 鞘翅交易

- 在 `config/ProjectE/custom_emc.json` 中加入 `minecraft:elytra = 131072`
- 玩家可以在 ProjectE 中以 131,072 EMC 购买鞘翅，也可以把多余鞘翅烧成 EMC
- 与其他可损耗装备一致，ProjectE 不按耐久折价；磨损鞘翅仍按同一价格计算
- 本版共保留 364 条显式 EMC 配置，没有改动其他物品的 EMC

### 实例

- HMCL 实例从 `Aurelune 0.8.0` 原地更名为 `Aurelune 0.8.1`
- 现有 Live World、Favorite Items 收藏设置和所有存档继续沿用
- 保留 0.8.0 快照作为配置回退
- 模组文件仍为 80 个，没有新增或删除模组

## 0.8.0 — 2026-12-15

物品收藏与误操作保护版本。

### 新增模组

- 加入 Favorite Items Forge 4.0.0+1.20.1
- 使用 CurseForge 官方文件 `favoriteitems-forge-4.0.0-1.20.1.jar`（文件 ID 10044673）
- 文件 SHA-256：`492e030b4bf8d09c41326edb4b9885499b94482626485d9a3e61a85a2ee65ed8`
- 纯客户端模组，只要求 Forge 47+ 和 Minecraft 1.20.1，没有额外前置

### 使用与范围

- 默认按住左 Alt 并左键点击物品，添加或取消收藏
- 收藏标记跟随物品移动、交换、装备和切换快捷栏位置
- 默认防止 Q/Ctrl+Q 丢弃、拖出界面、Shift 快速移入其他容器、拖拽分散和双击收集
- 可在游戏内设置打开默认关闭的 Additional Protection 和工具保护，并按动作调整
- 本模组没有公开承诺覆盖所有熔炉燃料、交易、配方或模组机器消耗；这些场景仍需单独核对

### 实例与验证

- HMCL 实例从 `Aurelune 0.7.2` 原地更名为 `Aurelune 0.8.0`
- 正式实例保留原有 Live World 和其他存档，没有打开或改写世界
- 模组文件从 79 个增至 80 个；主菜单把内嵌依赖一并显示为 88 项
- 正式实例实测启动到主菜单，Favorite Items 初始化成功，Sound engine 正常，日志没有模组加载错误
- 本版不包含此前研究草稿中的物品锁或 EMC 改动；鞘翅 EMC 保持 0.7.2 原状

## 0.7.2 — 2026-12-15

Forge 启动窗口兼容修复。

### 修复

- 关闭 Forge 的早期加载窗口：`config/fml.toml` 中 `earlyWindowControl = false`
- 修复 Linux/NVIDIA 环境下启动时出现 “Failed to initialize graphics window with current settings / trouble handing off the window” 的提示
- 正式实例实测启动到主菜单，Sound engine 正常启动，日志不再出现 `ERROR DISPLAY` 或窗口交接失败
- 不修改模组、显卡驱动、光影和游戏内渲染设置；代价是模组加载期间不再显示 Forge 的早期进度画面，主菜单仍正常出现

### 实例与配置

- 正在玩的 HMCL 实例原地更名为 `Aurelune 0.7.2`，现有世界继续沿用
- 0.7.1 快照保持不变，作为回退版本
- 模组数量保持 79，不要求创建新世界

## 0.7.1 — 2026-12-15

普通玻璃板 EMC 补价。

### 修复

- 普通玻璃板 `minecraft:glass_pane` 明确设为 **1 EMC**
- ProjectE 根据“6 个玻璃做 16 个玻璃板”得到每个 0.375 EMC，再向零取整为 0；明确价格避免玻璃板无法出售
- 其他 16 种染色玻璃板仍按各自染料和玻璃的配方计算，不覆盖原值

### 实例与验证

- 正在玩的 HMCL 实例从 `Aurelune 0.7.0` 原地更名为 `Aurelune 0.7.1`，现有世界和游玩数据继续沿用
- 0.7.0 快照保持不变，作为回退版本
- 模组数量保持 79，不新增依赖，也不要求创建新世界
- 自定义 EMC JSON 有效，条目没有重复

## 0.7.0 — 2026-12-15

物品 EMC 覆盖扩展版。

### 实际扫描

- 在当前 79 个模组和 ProjectE 实际配方环境中生成 EMC 映射
- ProjectE 加载的 EMC 对象从 2,536 条增加到 3,181 条
- 从物品模型、名称、配方和战利品记录整理出 2,084 个普通可接触物品
- 检查清单中的无价物品从 904 个减少到 314 个，新增定价 590 个
- 额外检查原版及模组矿石倍产链；矿石方块和粗矿黑名单保持开启，不为矿石方块强行设价

### 补充价格

- 粗铁 256、粗金 2,048、粗铜 128；粗矿块按九份粗矿计算
- Blue Skies 的粗 Aquite、Charoite、Falsite、Horizonite、Ventium 按对应宝石或金属定价
- Twilight Forest 的 Ironwood、Steeleaf、Knightmetal、Fiery 装备，以及 Undergarden 的 Cloggrum、Froststeel、Forgotten 装备获得完整价格
- 补充三个维度的常见食材、植物、菌菇、石材、台阶、砖块、箱子、炼金设施和实用工具
- 保留首领钥匙、奖杯、挑战奖励、随机奖励袋、创造/调试物品和动态蓝图等不固定定价，避免购买稀有内容绕过探索或用随机产出套利
- 完整规则、数值和排除原因见 `EMC定价说明.md`

### 实例与验证

- 正在玩的 HMCL 实例从 `Aurelune 0.6.0` 原地更名为 `Aurelune 0.7.0`，现有世界和游玩数据继续沿用
- 0.6.0 快照保持不变，作为回退版本
- 模组数量保持 79，不新增依赖，也不要求创建新世界
- 临时独立世界实际重新生成 EMC 表：3,181 条加载对象，没有自定义 EMC 解析或映射异常
- 正式实例启动到主菜单，确认 79 个模组和新增 EMC 配置可以加载

## 0.6.0 — 2026-12-15

村民 EMC 定价版。

### 村民与 EMC

- 给 Easy Villagers 抱起的 `easy_villagers:villager` 定价 **2,048 EMC**
- 农民、图书管理员、铁匠等所有职业，以及不同等级、不同交易的村民都按同一价格兑换
- 兑换不会检查职业或交易内容；村民实体记录随物品一起交出，因此出售时不需要先清空职业
- 用 EMC 换到的是没有实体记录的新村民，放到地上后是未就业状态；需要职业时再放对应工作台
- 村民繁殖会持续产生可兑换物品，因此这是可持续的 EMC 来源；2,048 的定价用于控制它相对于其他生产方式的速度

### 实例与配置

- 正在玩的 HMCL 实例从 `Aurelune 0.5.0` 原地更名为 `Aurelune 0.6.0`，现有世界和游玩数据继续沿用
- 同步更新 HMCL 版本元数据和启动器选中的实例
- 0.5.0 快照保持不变，作为回退版本
- 模组数量保持 79，不新增依赖，也不要求创建新世界

### 验证

- 实例与版本快照中的 ProjectE 自定义 EMC 配置都包含 `easy_villagers:villager = 2048`
- 自定义 EMC JSON 格式有效；Easy Villagers 仍为 1.20.1-1.1.39，ProjectE 仍为 PE1.0.1
- HMCL 实例及版本元数据均指向 `Aurelune 0.6.0`，且实例仍以自身目录作为运行目录
- 0.6.0 实例实际启动到主菜单，79 个模组加载完成；日志没有 ProjectE 自定义 EMC 解析错误或本配置引起的致命错误
- 验证期间没有打开现有世界，`saves/Live World` 原地保留

## 0.5.0 — 2026-12-15

干净新世界与物品物流换代版。

### 更换物流

- 移除 Pipez 1.20.1-1.2.26；它会把管道实体状态放进 `has_data` 方块状态，Portable Blueprints 重放后会留下缺少实体数据的空壳管道
- 加入 Pretty Pipes 1.15.0，Forge 1.20.1、MIT、无强制额外依赖
- Pretty Pipes 自动从相邻方块计算网络连接；抽取、过滤、速度和优先级由管道中的模块保存
- Portable Blueprints 的 `nbtfix1` 会保存 Pretty Pipes 管道模块及方块实体
- Pretty Pipes 只传物品，不传流体、气体或能量；本整合包不再保留 Pipez
- 模组数量保持 79

### 新世界换代

- HMCL 实例从 `Aurelune 0.4.0` 更名为 `Aurelune 0.5.0`
- 删除正在玩实例中的旧 `Live World` 与全部旧世界自动备份
- 删除所有旧蓝图及备份副本；新版本不包含任何 `.bp`
- 不迁移 Pipez 方块、Pipez 设置或旧角色物品
- 创建新世界后由 Paxi 自动设置 `allowGlobalBlueprints=true` 与 `allowNBTDataCopy=true`

### 验证

- Pretty Pipes 与现有 Forge、Oculus、Embeddium 环境启动到主菜单
- 主菜单模组数量为 79，Pipez 不再加载
- 0.5.0 实例只保留新的整合包内容，`saves/` 为空
- 旧 0.4.0 版本快照仍保留在整合包库，供维护者回退；它不会再作为正在玩的 HMCL 实例出现
