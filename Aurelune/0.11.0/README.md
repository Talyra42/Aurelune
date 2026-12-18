# Aurelune 0.11.0 — Endless Odyssey

![Aurelune — Endless Odyssey 封面](../cover.jpg)

> 2026-12-18（最新）：按玩家要求移除 **Sophisticated Storage（精妙存储）**，模组 **81 → 80**；**Sophisticated Backpacks（精妙背包）** 及其必需前置 **Sophisticated Core（精妙核心）** 保留。EMC 自动定价随之在 80 模组环境从空白生成状态完整重算，结果见下方。
>
> 2026-12-18：按玩家要求把 EMC 改为**完全自动定价**——安装 AutoEMC 2.0.1，移除全部手工价格表。所有物品（包括全部方块物品）都会自动得到 EMC。旧版的村民 2,048、鞘翅 131,072 等手工/配方链价格已被 AutoEMC 的自动结果取代；最初的 81 模组数据已被移除精妙存储后的重算结果取代（见下方）。
>
> 2026-12-16：整合包更名为 **Aurelune — Endless Odyssey** 并重做封面与 HMCL 图标。旧版本目录（0.1.0–0.10.0）已按要求删除，历史由 Git 记录。

这是 0.10.0 之后持续维护的 0.11.0 快照。现有世界可以直接继续玩，不需要换代或迁移存档。

- Minecraft：1.20.1
- 加载器：Forge 47.4.29
- Java：21
- 模组：**80 个独立 jar**（含 2026-12-18 新增的 AutoEMC 2.0.1；已移除 Sophisticated Storage）
- 光影：Complementary Reimagined r5.10.1
- 实例名：`Aurelune 0.11.0`

本版本目录不包含 `saves/`。已有世界继续留在 HMCL 实例中。

## 下载与安装（推荐）

正式安装包由 GitHub Actions 打包并发布在 [GitHub Releases](https://github.com/Talyra42/aurelune/releases)。

1. 在最新 Release 的 **Assets** 中下载 `Aurelune-0.11.0.zip`（尚未包含 2026-12-18 日常修复，等待发版后会更新）；不要下载 GitHub 自动生成的 Source code 压缩包。
2. **不用解压**。打开 HMCL，把 zip 直接拖进启动器窗口，或在「安装整合包 → 导入本地整合包文件」中选择它。
3. 按提示确认安装。HMCL 会准备 Minecraft 1.20.1、Forge 47.4.29 和一个隔离的新实例，并把全部模组、光影、女仆模型、默认配置与键位解压到实例目录。
4. 安装完成后启动新实例即可；不要手动搬运 jar，也不要把模组放进 `.minecraft/mods`。

## EMC：完全自动定价（AutoEMC 2.0.1）

本包**不再手工维护 EMC 价格表**。`mods/autoemc-2.0.1.jar` 在服务器启动时检查所有注册物品：先让 ProjectE 自己按配方推算，再由 AutoEMC 补齐缺失项，算不出来的使用默认回退值。

移除精妙存储后，在库外临时 Forge 服务器中从**空的 `custom_emc.json`** 和清空的 AutoEMC 生成状态开始完整实测：

- AutoEMC 扫描到 **3,333 个注册物品**：其中 2,154 个已有 ProjectE EMC，**1,179 个缺价**；AutoEMC 把这 1,179 个全部补齐（`unresolvedNormalItems = 0`）
- 重启后 ProjectE 实际注册 **3,574 条** EMC；3,333 个物品（包括全部方块物品）都有 EMC；注册表未变时 AutoEMC 跳过重复扫描
- 自动生成的 1,179 条写在 `config/ProjectE/custom_emc.json`（这是 ProjectE 要求的位置，不是手工价格表）；AutoEMC 的归属与扫描状态在 `config/autoemc/generated_entries.json`、`config/autoemc/recipe_solve_state.json`

自动结果的例子（服务器实测；由 AutoEMC 默认设置决定，不保证经济平衡）：

- 村民 32 EMC、鞘翅 580 EMC、普通玻璃板 1 EMC、普通石台阶 1 EMC
- 钻石矿 16,384、深层绿宝石矿 32,768、远古残骸 1,000,000,000,000 EMC
- `theoneprobe:creativeprobe` 约 8.66×10¹⁵、`sophisticatedbackpacks:infinity_upgrade` 约 8.61×10¹⁵ EMC
- 刷怪蛋、Boss 生成器/奖杯、随机奖励袋等也会被自动定价

因此矿石方块现在可以购买/出售，创造与调试物品也有价格，重启日志会出现 **128 条 `EMC Exploit` 警告**。这些是玩家明确接受的默认自动回退结果；如果想改价，请改 AutoEMC 配置或用 `/autoemc rescan` 重算，不要手动编辑 `custom_emc.json`。详见 [EMC定价说明](EMC定价说明.md)。

## 物品收藏与中键整理

**Client Sort 3.82.2+1.20.1** 负责鼠标中键整理。Favorite Items 4.0.0 的发布清单会加载它的兼容层：整理时收藏物品保留原位置，其余格子正常排序，收藏标记留在对应物品上。

批量鼠标操作由 **Mouse Tweaks 2.25.1** 负责：滚轮转移、同类物品批量、左右键拖拽分配保持开启；精妙背包界面仍使用自己的整理功能。

## 物品收藏与误操作保护

**Favorite Items 4.0.0+1.20.1**：

- 在背包中悬停物品，按住**左 Alt + 左键**收藏或取消收藏
- 标记跟随物品移动、交换、装备、数字键换位和切换副手
- 默认阻止 Q 丢弃、拖到界面外、Shift 快速移入其他容器、拖拽分散和双击集合
- 游戏内设置提供默认关闭的 **Additional Protection** 和工具保护
- 纯客户端模组；许可为 All Rights Reserved，版权归原作者，详见 [NOTICE.md](../../NOTICE.md)

它公开说明的保护范围**不等于**对熔炉燃料、村民交易、配方消耗、ProjectE 转化和所有模组设备都生效。

## Forge 早期窗口

`config/fml.toml` 中：

```toml
earlyWindowControl = false
```

启动期间可能暂时看不到 Forge 加载进度，等主菜单出现即可；这不影响光影或游戏内渲染。这是沿用旧环境的兼容设置。

## 物品物流：Pretty Pipes

Pretty Pipes 1.15.0 用于物品物流（模块保存在管道方块自身数据里，蓝图可以保存/恢复）。Pipez 已完全移除。

### 最常用的摆法：农场送到箱子

```text
[农场]—[管道＋抽取模块]—[管道]—[箱子]
```

1. 在 JEI 找到 **Pipe** 和 **Low Extraction Module**。
2. 把管道从来源接到目标箱子；相邻管道自动连接成网络。
3. 手持抽取模块，右键紧贴来源的那根管道（一根管道三个模块槽）。
4. 空手右键管道，确认抽取方向并设置过滤。

目标箱子旁**不需要“接收模块”**。可以用 Filter Module、Speed Increase Module、Priority Module、Stack Limiter Module；可选的 Item Terminal / Crafting Terminal 不是基础运输前置。Pretty Pipes 只传输物品，不传输流体、气体或能量。

## 跨存档建筑蓝图

模组：**Portable Blueprints 2.0.11 + 本地 `nbtfix1` 修补**

1. 用 JEI 查看并合成 Scanner 和 Tablet。
2. 手持扫描器，右键建筑的两个对角，再对空气右键保存蓝图。
3. 从平板生成蓝图物品，右键地面确定原点，再右键空气打开摆放界面。
4. 可调整旋转、镜像、位置、材料和 ProjectE EMC 开关；生存摆放可从背包或绑定容器扣材料。
5. 手持蓝图时用方向键微调原点。

`nbtfix1` 让蓝图能保存/恢复 Easy Villagers 农场的村民记录、Pretty Pipes 的模块与连接状态、机器设置和容器内容。**这会复制机器和容器里的内容**，不要把不希望复制的贵重库存放进反复部署的蓝图。走动的鸡、牛、女仆等世界实体不会随蓝图保存。

## 自动默认规则

Paxi 从 `config/paxi/datapacks/aurelune_defaults/` 自动加载默认数据包，新世界及每次打开世界会应用：

```text
gamerule allowGlobalBlueprints true
gamerule allowNBTDataCopy true
```

## HMCL 手动同步（备用）

1. 使用 Minecraft 1.20.1、Forge 47.4.29、Java 21。
2. HMCL 实例名应为 `Aurelune 0.11.0`，开启版本隔离。
3. 同步本目录的 `mods/`、`config/`、`defaultconfigs/`、`options.txt`、`resourcepacks/`、`shaderpacks/`、`tlm_custom_pack/`、`icon.jpg` 到实例；不要把快照里的 `manifest.json` 当作 HMCL 实例清单文件。
4. 启动后确认加载 Favorite Items、Client Sort、Mouse Tweaks、Pretty Pipes、Sophisticated Backpacks 和 AutoEMC；整合包有 **80 个独立模组 jar**（不含 Sophisticated Storage）。

## 当前配置摘要

- 小地图右上角；YSM 左上角；Jade 顶部中间；The One Probe 关闭
- 缩放 `C`；Favorite Items 收藏 `左 Alt + 左键`；中键整理鼠标中键（收藏物品保持原位）
- 精妙背包 `B`；汤姆终端 `Ctrl+B`；Easy Villagers 抱起 `H`、刷新交易 `J`
- ProjectE 额外功能 `Z`；女仆下坐骑 `;`；蓝图原点微调方向键

完整键位见仓库根目录说明及实例 `options.txt`。

## 2026-12-18 验证记录

- 移除 Sophisticated Storage 后，在库外临时 Forge 服务器加载 31 个服务端模组（涵盖全部会登记物品的模组及必需前置；纯客户端模组不影响 EMC 映射），清空 `custom_emc.json` 和 AutoEMC 生成状态后启动：
  - 首启：AutoEMC 扫描 3,333 个物品，2,154 已有 ProjectE EMC、1,179 缺价，全部自动补齐并写入 1,179 条（`unresolvedNormalItems = 0`）
  - 重启：ProjectE 注册 3,574 条 EMC；日志 128 条 `EMC Exploit` 警告（默认自动回退的已接受副作用）；AutoEMC 跳过重复扫描
- 自动化测试使用的是临时服务器的**新建超平坦世界**，没有打开玩家世界；没有启动 Windows 客户端实测。
- 移除前（81 模组）的首轮 AutoEMC 数据（3,478 个物品 / 1,219 条 / 3,801 条 / 122 条警告）已被本轮 80 模组重算结果取代。
- 更早的发布验证（0.11.0 原版）：主菜单、收藏整理、Windows HMCL 导入等历史记录见 Git 历史与 [CHANGELOG.md](CHANGELOG.md)。

## 已知无害警告

- MrCrayfish 更新 JSON 解析失败
- Oculus / Embeddium mixin taint
- Avaritia 朝向模型变体
- Ore Excavation 中文语言文件格式
- Traveler's Titles 声音注册顺序
- Complementary 对 Terralith 新群系的未知 uniform
- Open Parties 可选 party/permission 系统未注册
- AutoEMC 默认回退导致的 128 条 `EMC Exploit` 警告（玩家接受）
