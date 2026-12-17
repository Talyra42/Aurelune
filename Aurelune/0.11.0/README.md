# Aurelune 0.11.0 — Endless Odyssey

![Aurelune — Endless Odyssey 封面](../cover.jpg)

> 2026-12-16：整合包更名为 **Aurelune — Endless Odyssey** 并重做封面与 HMCL 图标；版本号仍为 0.11.0，模组与玩法配置未改。旧版本目录（0.1.0–0.10.0）已按用户要求删除，历史由 Git 记录。Paxi 默认数据包路径与命名空间更新为 `aurelune_defaults` / `aurelune`，规则不变，尚未在 Windows 世界中重新验证。

这是 0.10.0 之后的**收藏整理兼容修复版**。现有世界可以直接继续玩，不需要换代或迁移存档。

- Minecraft：1.20.1
- 加载器：Forge 47.4.29
- Java：21
- 模组：80 个独立 jar
- 光影：Complementary Reimagined r5.10.1
- 实例名：`Aurelune 0.11.0`

本版本目录不包含 `saves/`。0.11.0 原地接替 0.10.0 实例，玩家已有的世界继续留在 HMCL 实例中。

## 下载与安装（推荐）

正式安装包在维护者推送版本标签后由 GitHub Actions 打包，发布在 [GitHub Releases](https://github.com/Talyra42/aurelune/releases)。

1. 在最新 Release 的 **Assets** 中下载 `Aurelune-0.11.0.zip`；不要下载 GitHub 自动生成的 Source code 压缩包。需要校验时可同时下载 `Aurelune-0.11.0.zip.sha256`。
2. **不用解压**。打开 HMCL，把 zip 直接拖进启动器窗口；也可以在「安装整合包 → 导入本地整合包文件」中选择它。
3. 按提示确认安装。HMCL 会按包内清单准备 Minecraft 1.20.1、Forge 47.4.29 和一个隔离的新实例（默认名为 `Aurelune 0.11.0`），并把全部模组、光影、女仆模型、默认配置与键位解压到实例目录。首次安装需要联网准备游戏与加载器；游戏使用 Java 21，可在 HMCL 的实例设置中安装。
4. 安装完成后启动新实例即可。不需要手动搬运 jar，也不要把模组放进 `.minecraft/mods`。

这个 zip 是**自包含的 CurseForge 格式整合包**（`manifest.json` + `overrides/`），不依赖启动器再去 CurseForge 下载模组，已在 HMCL 3.17.3 实际导入验证。已有手动同步的实例和存档不会被改动；继续玩原来的实例就不必重新导入。其他启动器与 Mac/Linux 未逐一验证。

想手动检查文件时，解压 zip 后查看 `overrides/` 即可；真正安装时直接把原 zip 拖进 HMCL，不要先解压再拖文件夹。

## 收藏物品与中键整理

改用 **Client Sort 3.82.2+1.20.1** 负责鼠标中键整理。

Favorite Items 4.0.0 的发布清单会实际加载 Client Sort 兼容层。整理时，收藏物品保留在原位置，其余未收藏格子正常排序，收藏标记留在对应物品上。

先前加入的 Inventory Sorter 虽然 jar 内有 Favorite Items 兼容配置，但该配置未写入发布清单的 `MixinConfigs`，因此从未加载。现在已移除 Inventory Sorter，避免占用中键却绕过收藏保护。

批量鼠标操作统一由 Mouse Tweaks 负责：滚轮转移、同类物品批量、左右键拖拽分配均保持开启。重复提供鼠标批处理和整理的 Inventory Essentials 已完整移除；精妙存储或精妙背包界面仍使用它们各自的整理功能。

## 鞘翅 EMC

鞘翅 `minecraft:elytra` 的 EMC 为 **131,072**，可以用 EMC 购买，也可以把多余鞘翅烧成 EMC。价格约等于 16 颗钻石的基准价值。

与其他可损耗装备一样，ProjectE 按物品种类定价，不按剩余耐久折价。因此磨损过的鞘翅出售时仍按 131,072 EMC 计算，重新购买得到的是满耐久鞘翅。

## 物品收藏与误操作保护

新增客户端模组 **Favorite Items 4.0.0+1.20.1**。

- 在背包中悬停物品，按住**左 Alt + 左键**即可收藏或取消收藏
- 收藏标记跟随物品：移动、交换、装备、数字键换位和切换副手后仍保留
- 默认阻止 Q 丢弃、拖到界面外、Shift 快速移到其他容器、拖拽分散和双击集合
- 游戏内设置还提供默认关闭的 **Additional Protection** 和工具保护，可以按动作分别限制放置、食用、使用物品或使用工具
- 它是纯客户端模组，不需要在服务端额外安装
- 许可为 All Rights Reserved；第三方文件的版权与许可仍归原作者，详见仓库根目录 [NOTICE.md](https://github.com/Talyra42/aurelune/blob/main/NOTICE.md)。本整合包与 Favorite Items 作者无隶属关系，也不代表作者认可本整合包

Favorite Items 主要用于防止误丢、误快速转移和误使用。它公开说明的保护范围**不等于**对熔炉燃料、村民交易、工作台/机器配方消耗、ProjectE 转化和所有模组设备都生效。不要把收藏当作“绝对不可能被任何方式消耗”的保证；涉及这些操作时仍要先确认模组的实际拦截结果。

## Forge 早期窗口

`config/fml.toml` 中已设置：

```toml
earlyWindowControl = false
```

Forge 默认会先打开自己的加载进度窗口，再把它移交给 Minecraft。这个 Linux/NVIDIA 环境交接时曾提示窗口初始化失败。关闭早期窗口后，不再执行这一步，实测可以正常启动到主菜单。启动期间可能暂时看不到加载进度，等主菜单出现即可；这不会关闭光影或游戏内渲染。

## 普通玻璃板

原版普通玻璃板 `minecraft:glass_pane` 定价为 **1 EMC**。

六个普通玻璃合成十六块玻璃板，按配方自动折算得到每个 0.375 EMC；ProjectE 会向零取整，于是把它当作无价物品。现在给普通玻璃板设置明确价格，多出来的玻璃板可以直接出售。16 种染色玻璃板继续使用各自染料和玻璃配方算出的价格。

## 物品 EMC 覆盖（0.7.0 扫描基线）

0.7.0 当时按实际物品、配方和战利品重新生成 EMC 表。ProjectE 加载的 EMC 对象从 **2,536 条**增加到 **3,181 条**；普通可接触物品检查清单中，无价物品从 904 个减少到 314 个。

后续 0.7.1 补入普通玻璃板，0.8.1 补入鞘翅；当前 0.11.0 的 ProjectE 实际注册 **3,183 条** EMC。

- 粗铁、粗金、粗铜和主要模组粗矿现在都有对应成品价格
- 三个探索维度的常见食材、植物、木材、石材、装饰方块、工具和装备都纳入 EMC
- 储物箱、背包升级以及不能靠普通配方计算的设施补充了明确价格
- 矿石方块仍然没有 EMC，避免买入后用幸运效果反复增产；首领钥匙、奖杯、随机奖励袋和动态蓝图也保留无价，避免直接购买挑战奖励或利用随机产出套利

价格规则、具体数值和未定价范围见 [EMC定价说明](EMC定价说明.md)。

## 村民 EMC

Easy Villagers 抱起的村民物品 `easy_villagers:villager` 定价为 **2,048 EMC**。

- 玩家达到价格后，可以直接从 EMC 换取一个新村民，不必再专程找村庄
- 换到的新村民没有职业和交易记录，放下后再给对应工作台即可就业
- 农民、图书管理员、铁匠等**所有职业**都能出售；等级和交易好坏不影响价格
- 出售时连同职业、等级和交易记录一起换成 EMC，因此多余的专业村民也不会浪费

这是统一按“一个村民”定价。买家不能指定职业，也不能通过 EMC 直接买到一个拥有现成交易的村民。村民可以持续繁殖，所以它也会成为可持续的 EMC 来源；2,048 EMC 的价格兼顾了方便使用和长期成长，不会便宜到取代专门的 EMC 生产设施。

## 本版验证

- 正式实例实际启动到主菜单，Favorite Items 和 Client Sort 正常加载，Sound engine 正常启动
- 继承的玻璃板和鞘翅 EMC 均在当前配置中；隔离世界实测 ProjectE 注册 3,183 条 EMC
- 已核对 Favorite Items 的 `MixinConfigs` 包含 `favoriteitems.mixins.clientsort.json`，且兼容目标 `LockedInSlotsCompat.isLocked(Slot)` 在 Client Sort 中实际存在
- Inventory Essentials 和 Inventory Sorter 均不在实例中；Mouse Tweaks 的拖拽、滚轮和批量转移模块保持开启
- **2026-12-15 玩家在 Live World 实测通过**：重新收藏物品后使用鼠标中键整理，收藏标记仍留在原物品上
- 自动维护验证阶段没有打开 Live World；上述结果来自随后由玩家完成的实际游玩验证
- **2026-12-17 Windows 打包验证**：与 GitHub Release 附件 SHA-256 相同的 zip 在库外隔离的 HMCL 3.17.3 中实际导入安装成功（默认实例 `Aurelune 0.11.0`）；80 个模组、147 个配置文件、光影、女仆模型和 `options.txt` 等与快照逐字节一致，安装日志无致命错误。只验证了安装，没有启动游戏；临时实例、启动器数据和下载缓存已清理，未触碰原 HMCL 配置或任何存档

## 继承自 0.7.1 的验证

- 普通玻璃板以 `minecraft:glass_pane = 1` 写入自定义 EMC 配置
- 自定义 EMC JSON 有效，363 条明确价格没有重复项
- 模组数量保持 79，配置目录不包含世界

## 继承自 0.7.0 的验证

- 在独立的临时世界中用全部 79 个模组重新计算，ProjectE 实际加载 3,181 条 EMC 对象
- 自定义 EMC 配置通过实际映射计算，没有解析错误、重复 ID 或未知物品导致映射失败
- 0.7.0 正式实例启动到主菜单，模组数量保持 79
- HMCL 选中实例、版本元数据和运行目录都已对应 `Aurelune 0.7.0`
- 本次维护没有打开或改写正在玩的 `Live World`

## 继承自 0.6.0 的验证

- 0.6.0 实例实际启动到主菜单，79 个模组加载完成
- ProjectE 自定义 EMC 配置格式有效，本次新增的村民定价没有产生解析错误
- 村民物品的统一价格和所有职业按基础物品兑换的行为已经验证

## 继承自 0.5.0 的验证

- Pretty Pipes 1.15.0 在 Forge 1.20.1、Oculus、Embeddium 和其余 78 个模组下正常加载
- 模组数量仍为 79；Pipez jar 已移除
- HMCL 0.5.0 版本能启动到主菜单，没有 Pretty Pipes 相关的类冲突、依赖缺失或致命错误
- Portable Blueprints 已使用本地 `nbtfix1` 修补版，原版会漏掉的带物品栏方块实体现在会被保存
- Paxi 默认数据包继续让每个新世界自动启用 `allowGlobalBlueprints` 与 `allowNBTDataCopy`
- 0.5.0 曾为干净新世界换代，不迁移旧 Pipez 方块、旧蓝图或旧存档

## 物品物流：Pretty Pipes

Pipez 的方块状态里带有 `has_data`，Portable Blueprints 摆放时可能只放出一个没有管道实体的空壳。数百根管道靠模组专用兼容层修补既不可靠，也让蓝图长期绑定 Pipez 的内部实现。0.5.0 因此改用 **Pretty Pipes 1.15.0**。

Pretty Pipes 更适合蓝图的原因：

- 管道根据相邻管道和容器自动连接，不需要逐根切换“接收/抽取面”
- 抽取、过滤、速度、优先级都由插入管道的模块决定
- 模块保存在管道自身的方块数据里，修补后的 Portable Blueprints 可以随蓝图保存和恢复
- 网络关系从相邻方块实时计算，不保存会因复制而冲突的全局网络编号
- 没有强制依赖、没有能量前置、没有任务或殖民地系统，许可为 MIT

### 最常用的摆法：农场送到箱子

```text
[农场]—[管道＋抽取模块]—[管道]—[箱子]
```

1. 在 JEI 的 Pretty Pipes 分类里找到 **Pipe（管道）** 和 **Low Extraction Module（低级抽取模块）**。
2. 把管道从来源机器或容器接到目标箱子。相邻管道会自动连成网络。
3. 手持抽取模块，右键**紧贴来源的那根管道**。一根管道有三个模块槽。
4. 空手右键这根管道，确认贴着来源的方向，并设置过滤等选项。这样就会自动抽取并送往网络中的可用容器。

目标箱子旁**不需要“接收模块”**。如果一根管道同时贴着多个容器，空手右键时选择从哪一侧抽取即可。**Pipe Wrench（管道扳手）** 用于外形和装饰，不是基础运输的必需配置工具。

抽得太慢时换中级或高级抽取模块。需要限制去向时，在目标容器旁加入过滤模块：

| 想要的效果 | 管道模块 |
|---|---|
| 只让指定物品进箱子 | Filter Module（过滤模块） |
| 提高抽取速度 | Speed Increase Module（加速模块） |
| 多个箱子时优先进入其中一个 | Priority Module（优先级模块） |
| 防止一次塞入过多物品 | Stack Limiter Module（堆叠限制模块） |

可选的 **Item Terminal** 可浏览整个物品网络；**Crafting Terminal** 支持从 JEI 填写配方。它们不是基础管道运行的前置。

Pretty Pipes 只负责物品，不传输流体、气体或能量。本整合包没有需要它的动力机器体系，Pipez 已完全移除，避免再出现“外观放对了但管道其实是空壳”的两套物流。

## 跨存档建筑蓝图

模组：**Portable Blueprints 2.0.11 + 本地 `nbtfix1` 修补**

### 扫描和摆放

1. 用 JEI 查看并合成 Scanner 和 Tablet。
2. 手持扫描器，右键建筑的两个对角，再对空气右键保存蓝图。
3. 从平板生成蓝图物品，右键地面确定原点，再右键空气打开摆放界面。
4. 可通过界面调整旋转、镜像、位置、材料和 ProjectE EMC 开关。
5. 生存摆放可从背包或绑定的箱子等容器扣材料；按住 Shift 右键容器可把它绑定为材料箱。
6. 手持蓝图时用方向键微调原点。

蓝图可以导出到实例本地文件夹并在另一个存档导入。新世界默认允许跨存档蓝图，不需要手动输入命令。

### NBT 修补的边界

Easy Villagers 把村民存成农场方块内部的物品数据。原版 Portable Blueprints 遇到对外提供物品栏的方块实体会跳过整份数据，所以村民和机器配置会丢。`nbtfix1` 取消了这项错误判断。

蓝图现在可以保存并恢复：

- Easy Villagers 农场中的村民记录
- Pretty Pipes 的抽取、过滤、速度和优先级模块及管道连接状态
- 机器设置和容器内容

这将复制机器和容器里的内容。不要把不希望复制的贵重库存放进准备反复部署的蓝图。走动的鸡、牛、女仆等真正的世界实体不属于方块实体，仍不会随蓝图保存。

## 自动默认规则

Paxi 从 `config/paxi/datapacks/aurelune_defaults/` 自动加载默认数据包：

```text
gamerule allowGlobalBlueprints true
gamerule allowNBTDataCopy true
```

新世界第一次创建时自动生效，以后每次打开世界也会重新应用。

## 魂符 EMC

魂符 `touhou_little_maid:smart_slab` 定价为 **8,192 EMC**。空魂符可出售并按同价重新购买。

ProjectE 只按物品类型识别魂符，不能判断里面是否存有女仆。不要出售已经存入女仆的魂符。

## HMCL 手动同步（备用）

一般玩家直接按上面的「下载与安装」使用 Release zip 即可；下面仅用于维护者把快照手动同步到库外实例，或离线环境手工安装。

1. 使用 Minecraft 1.20.1、Forge 47.4.29、Java 21。
2. HMCL 实例名应为 `Aurelune 0.11.0`。
3. 开启版本隔离，运行目录必须指向实例文件夹，不能指向 `.minecraft` 根目录。
4. 把本目录中的 `mods/`、`config/`、`defaultconfigs/`、`options.txt`、`resourcepacks/`、`shaderpacks/`、`tlm_custom_pack/` 和 `icon.jpg` 同步到实例；`README.md`、`CHANGELOG.md`、`EMC定价说明.md`、`MODLIST.txt` 等说明文档可一并复制。不要把快照里的 `manifest.json` 当作 HMCL 实例清单文件使用。
5. 启动后确认加载 Favorite Items、Client Sort、Mouse Tweaks 和 Pretty Pipes；整合包有 80 个独立模组 jar。
6. 现有 0.10.0 世界可以继续使用；只有仍在用旧 Pipez 方块或蓝图的世界才需要重新开始。

## 当前配置摘要

- 小地图：右上角
- YSM：左上角
- Jade：顶部中间
- The One Probe：关闭
- 缩放：`C`
- Favorite Items 收藏 / 取消收藏：`左 Alt + 左键`
- 中键整理：鼠标中键（收藏物品保持原位）
- 精妙背包：`B`
- 汤姆终端：`Ctrl+B`
- Easy Villagers 抱起：`H`；刷新交易：`J`
- ProjectE 额外功能：`Z`
- 女仆下坐骑：`;`
- 蓝图原点微调：方向键

完整键位见版本目录中的 `README.md` 及实例 `options.txt`。

## 已知无害警告

- MrCrayfish 更新 JSON 解析失败
- Oculus / Embeddium mixin taint
- Avaritia 朝向模型变体
- Ore Excavation 中文语言文件格式
- Traveler's Titles 声音注册顺序
- Complementary 对 Terralith 新群系的未知 uniform
- Open Parties 可选 party/permission 系统未注册
