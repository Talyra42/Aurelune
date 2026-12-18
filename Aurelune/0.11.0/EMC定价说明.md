# EMC 定价说明

2026-12-18 按玩家要求，本整合包的 EMC 改为**完全自动定价**：不再维护手工价格表，安装 **AutoEMC 2.0.1**（Forge 1.20.1），由它扫描全部物品和配方并自动补齐 ProjectE 算不出的价格。玩家已明确接受 AutoEMC 的默认回退策略。

同日移除精妙存储（Sophisticated Storage）后，在 80 模组环境里清空 AutoEMC 的生成状态和 `custom_emc.json`，从空白完整重算。以下为这次重算的最终实测结果；移除精妙存储前（81 模组）的首轮数据已被取代。

## 当前机制

- 安装的模组：`mods/autoemc-2.0.1.jar`（[AutoEMC 2.0.1](https://modrinth.com/mod/autoemc)，Modrinth Forge 1.20.1 版本，SHA-256 `007c0af0b150d9444e3c171b3305d88dbeaa36765a9bd9eeb2169be6a6babb37`，All Rights Reserved）
- 本次测试在库外临时 Forge 服务器进行：从空白的 `custom_emc.json` 和清空的 AutoEMC 生成状态开始，加载 31 个服务端模组（涵盖全部会登记物品的模组及必需前置）；纯客户端模组不影响 EMC 映射
- AutoEMC 扫描到 **3,333 个注册物品**：其中 2,154 个已有 ProjectE EMC，**1,179 个缺价**；AutoEMC 把这 1,179 个全部补齐（`unresolvedNormalItems = 0`），可用配方 4,677 条
- 重启后 ProjectE 实际注册 **3,574 条** EMC；3,333 个物品都有默认 EMC，**包括全部方块物品**；注册表未变时 AutoEMC 跳过重复扫描
- AutoEMC 会把自动生成的价格写回 `config/ProjectE/custom_emc.json`（当前 1,179 条）——这只是因为 ProjectE 只从该文件读取额外 EMC，**它不是手工价格表**；不要手动改它
- AutoEMC 自己的状态在 `config/autoemc/`：`generated_entries.json` 记录它拥有/管理的 1,179 条价格，`known_items.json` 记录 3,333 个已知物品，`recipe_solve_state.json` 记录扫描签名；`config/autoemc-common.toml` 是默认配置（未更改设置）
- 扫描签名一致且没有新物品时，AutoEMC 在启动时跳过重复扫描；新增/删除模组或更改设置后会重新扫描

## 自动定价的数值与已接受的副作用

数值完全由 AutoEMC 的配方推算 + 默认回退决定，没有人工挑选。以下数值是在上面的服务器测试中得到的结果；它们会随 AutoEMC 的算法、配置和模组变化而变：

- 旧的手工价格也全部被自动结果取代：`easy_villagers:villager` 32 EMC（原手工 2,048）、`minecraft:elytra` 580 EMC（原手工 131,072）
- 低于 1 EMC 的台阶、玻璃板被 AutoEMC 设为 **1 EMC**（例如 `minecraft:glass_pane`、`minecraft:stone_slab`、蓝天的多种台阶）
- 矿石方块也被定价：例如钻石矿 16,384、深层绿宝石矿 32,768、远古残骸 1,000,000,000,000 EMC
- 创造/调试/终局物品也会被定价，例如 `theoneprobe:creativeprobe` 8,658,653,990,549,217、`sophisticatedbackpacks:infinity_upgrade` 8,613,633,962,826,949 EMC
- 刷怪蛋、Boss 生成器/奖杯、随机奖励袋等由默认回退定价（测试中多数为 8 / 32 EMC），可被 EMC 购买
- 重启后 ProjectE 日志出现 **128 条 `EMC Exploit` 警告**——这是 AutoEMC 默认回退（尤其是 1 EMC 的低值方块/台阶和矿石定价）与 ProjectE 配方校验叠加的结果，玩家已知情接受这个取舍

**这些副作用不是疏忽，而是“全部自动定价、不保留手工例外”的直接结果。** 之前为了消除套利和保留探索奖励而做的所有手工清理与特殊定价已全部取消。

## 如何调整

- 不要手动编辑 `config/ProjectE/custom_emc.json` 来改价：那会重新引入“手工价格”，并且 AutoEMC 会把非自己生成的值当作玩家配置而避开覆盖
- 如确实要让 AutoEMC 重新计算，可用管理员命令 `/autoemc rescan`，或在 `config/autoemc-common.toml` 把 `alwaysRescan` 设为 `true` 后重启
- 价格由 AutoEMC 管理；想改变范围或回退策略，请改 `autoemc-common.toml` 的配置，而不是往 `custom_emc.json` 里手工加入条目
- 移除模组后如仍有已删物品的旧 EMC 条目残留，可像本次一样清空 AutoEMC 的生成状态（`config/autoemc/generated_entries.json`、`known_items.json`、`recipe_solve_state.json`）及 `custom_emc.json` 后重启，让 AutoEMC 从空白重新生成；不要手工修表

## 调研记录与许可

- AutoEMC 2.0.1（[GitHub](https://github.com/DKLYNTLY/autoemc)）是 All Rights Reserved；本项目按其许可把未修改的 jar 收入公开快照，版权归原作者 dklyntly（DarklyStudios）所有，详见仓库根目录 [NOTICE.md](../../NOTICE.md)
- 另查看过 **ProjectE Integration: Extensio**（MIT，ProjectE Integration 的分支）：只为特定模组提供配方映射和 NBT 回退，不能覆盖本包剩余方块，故未安装
