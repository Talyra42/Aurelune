# EMC 定价说明

2026-12-18 按玩家要求，本整合包的 EMC 改为**完全自动定价**：不再维护手工价格表，安装 **AutoEMC 2.0.1**（Forge 1.20.1），由它扫描全部物品和配方并自动补齐 ProjectE 算不出的价格。玩家已明确接受 AutoEMC 的默认回退策略。

## 当前机制

- 安装的模组：`mods/autoemc-2.0.1.jar`（[AutoEMC 2.0.1](https://modrinth.com/mod/autoemc)，Modrinth Forge 1.20.1 版本，SHA-256 `007c0af0b150d9444e3c171b3305d88dbeaa36765a9bd9eeb2169be6a6babb37`，All Rights Reserved）
- 旧的 263 条手工 `custom_emc.json` 已全部清空；以下统计来自清空后重新开始自动定价的库外临时 Forge 服务器测试
- ProjectE 自己的自动映射先注册了 **2,531 条** EMC
- AutoEMC 扫描到 **3,478 个注册物品**：其中 2,259 个已有 ProjectE EMC，**1,219 个缺价**；AutoEMC 把这 1,219 个全部补齐（`unresolvedNormalItems = 0`）
- 重启后 ProjectE 实际注册 **3,801 条** EMC；所有 3,478 个物品都有默认 EMC，**包括全部方块物品**（按客户端方块表与注册物品对照，原有约 246 个缺价方块物品也全部有价）
- AutoEMC 会把自动生成的价格写回 `config/ProjectE/custom_emc.json`（当前 1,219 条）——这只是因为 ProjectE 只从该文件读取额外 EMC，**它不是手工价格表**；不要手动改它
- AutoEMC 自己的状态在 `config/autoemc/`：`generated_entries.json` 记录它拥有/管理的 1,219 条价格，`recipe_solve_state.json` 记录扫描签名；`config/autoemc-common.toml` 是默认配置（未更改设置）
- 扫描签名一致且没有新物品时，AutoEMC 在启动时跳过重复扫描；新增/删除模组或更改设置后会重新扫描

## 自动定价的数值与已接受的副作用

数值完全由 AutoEMC 的配方推算 + 默认回退决定，没有人工挑选。以下数值是在上面的服务器测试中得到的结果；它们会随 AutoEMC 的算法、配置和模组变化而变：

- 旧的手工价格也全部被自动结果取代：`easy_villagers:villager` 32 EMC（原手工 2,048）、`minecraft:elytra` 580 EMC（原手工 131,072）、`sophisticatedstorage:copper_chest` 8 EMC（原手工/配方链 1,093）
- 低于 1 EMC 的台阶、玻璃板被 AutoEMC 设为 **1 EMC**（例如 `minecraft:glass_pane`、`minecraft:stone_slab`、蓝天的多种台阶）
- 矿石方块也被定价：例如钻石矿 16,384、深层绿宝石矿 32,768、远古残骸 1,000,000,000,000 EMC
- 创造/调试/终局物品也会被定价，例如 `theoneprobe:creativeprobe` 8,658,653,990,549,217、`sophisticatedbackpacks:infinity_upgrade` 8,613,633,962,826,949 EMC
- 刷怪蛋、Boss 生成器/奖杯、随机奖励袋等由默认回退定价（测试中多数为 8 / 32 EMC），可被 EMC 购买
- 重启后 ProjectE 日志出现 **122 条 `EMC Exploit` 警告**——这是 AutoEMC 默认回退（尤其是 1 EMC 的低值方块/台阶和矿石定价）与 ProjectE 配方校验叠加的结果，玩家已知情接受这个取舍

**这些副作用不是疏忽，而是“全部自动定价、不保留手工例外”的直接结果。** 之前为了消除套利和保留探索奖励而做的所有手工清理与特殊定价已全部取消。

## 如何调整

- 不要手动编辑 `config/ProjectE/custom_emc.json` 来改价：那会重新引入“手工价格”，并且 AutoEMC 会把非自己生成的值当作玩家配置而避开覆盖
- 如确实要让 AutoEMC 重新计算，可用管理员命令 `/autoemc rescan`，或在 `config/autoemc-common.toml` 把 `alwaysRescan` 设为 `true` 后重启
- 价格由 AutoEMC 管理；想改变范围或回退策略，请改 `autoemc-common.toml` 的配置，而不是往 `custom_emc.json` 里手工加入条目

## 调研记录与许可

- AutoEMC 2.0.1（[GitHub](https://github.com/DKLYNTLY/autoemc)）是 All Rights Reserved；本项目按其许可把未修改的 jar 收入公开快照，版权归原作者 dklyntly（DarklyStudios）所有，详见仓库根目录 [NOTICE.md](../../NOTICE.md)
- 另查看过 **ProjectE Integration: Extensio**（MIT，ProjectE Integration 的分支）：只为特定模组提供配方映射和 NBT 回退，不能覆盖本包剩余方块，故未安装
