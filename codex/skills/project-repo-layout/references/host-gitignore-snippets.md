# 工程忽略规则

下面是起点。每项相对实际工程根，写入仓库根的 `.gitignore` 时加上完整工程目录前缀。例如 Unity 放在 `client/` 时用 `/client/[Ll]ibrary/`。规则放在工程目录自己的 `.gitignore` 时，以该目录为根。技术栈未知时省略规则块。

| 工程 | 按需加入的项目产物 |
|---|---|
| Godot 4 | `.godot/`。4.0 还应排除可能含凭据的 `export_presets.cfg`。4.1 及以后按工程使用情况纳入导出预设。[Godot 4 官方说明](https://docs.godotengine.org/en/stable/tutorials/best_practices/version_control_systems.html) |
| Godot 3 | `.import/`、`.mono/`、`export_presets.cfg`。保留与资源同名的导入设置及工程需要的元数据。[Godot 3 官方说明](https://docs.godotengine.org/en/3.6/tutorials/best_practices/version_control_systems.html) |
| Unity | `[Ll]ibrary/`、`[Tt]emp/`、`[Oo]bj/`、`[Ll]ogs/`、`[Uu]ser[Ss]ettings/`。资源和关联的 `.meta`、`Packages/`、`ProjectSettings/` 可入库。[Unity 忽略模板](https://github.com/github/gitignore/blob/main/Unity.gitignore) |
| Unreal | `DerivedDataCache/`、`Intermediate/`、`Saved/`、本地可重建的 `Binaries/`。保留 `Config/` 和 `Content/`，先核对 `Build/` 中平台配置和素材的用途。[Unreal 目录结构](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-directory-structure) |
| Web / Node | `node_modules/` 与实际生成的 `dist/`、`.next/` 等。保留锁文件 |
| Python | `.venv/`、`__pycache__/`、`.pytest_cache/`。缓存可能出现在工程子目录 |
| Rust / CMake | Rust 的 `target/`，或 CMake 配置所用的构建输出目录 |

校验样例应同时覆盖缓存路径与正式文件。例如 Unreal 的 `unreal/Saved/Logs/game.log` 和 `unreal/Build/Windows/Application.ico`，或 Unity 的 `unity/Library/cache`、`unity/Assets/Player.prefab.meta` 和顶层 `assets/`。
