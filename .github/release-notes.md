# $title

**下载附件里的 `$asset`，不用解压，直接拖进 HMCL 安装。**

## 安装步骤

1. 在本页 **Assets** 中下载 `$asset`（约 $size_mb MiB）。不要下载 GitHub 自动生成的 “Source code” 压缩包，那个只是仓库源码，不是可安装的整合包。
2. 打开 HMCL，把下载好的 zip 直接拖入启动器窗口；也可以使用「安装整合包 → 导入本地整合包文件」选择它。
3. 按提示确认安装。HMCL 会根据包内清单自动准备 Minecraft $minecraft、$loader $loader_version 和新实例（默认名为 `Aurelune $version`），并把全部模组、光影、女仆模型、配置与键位放进实例。
4. 安装完成后启动新实例。首次安装需要联网下载游戏与加载器；游戏使用 Java $java，可在 HMCL 的实例设置中安装。

   - 不需要手动解压 zip，也不需要把任何 jar 放进 `.minecraft/mods`。
   - 已有的手动实例、整合包目录和世界不会被改动；继续玩原来的存档就不必重新安装。
   - 这是自包含的 CurseForge 格式整合包（`manifest.json` + `overrides/`），由打包脚本校验。0.11.0 已在 HMCL 3.17.3 上实际导入安装成功；其他启动器与 Mac/Linux 未逐一验证，后续版本的实际验证范围见该版本 README。

## 文件校验

- `$asset` 的 SHA-256：`$sha256`
- 同一 Release 附件里的 `$sha_asset` 保存了同样的校验值，例如：`sha256sum -c $sha_asset`，或 PowerShell `Get-FileHash -Algorithm SHA256 $asset`。

## 关于本包

- 版本：**$version**，$title
- 完整内容：ProjectE + Avaritia、$mod_count 个 $loader 模组、Complementary Reimagined 光影、女仆模型包、整合包配置与文档。
- 更新说明、EMC 定价与键位见仓库：[$repo_url]($repo_url)。安装后的实例目录中也带有 `README.md`、`CHANGELOG.md`、`EMC定价说明.md`、`MODLIST.txt` 和 `NOTICE.md`。
- 本整合包为非官方玩家整合包，与 Mojang/Microsoft、Forge、HMCL 或任何模组作者均无隶属关系。第三方模组、光影和模型资源的版权归原作者所有，适用各自许可；详见包内 `NOTICE.md` 与仓库声明。
