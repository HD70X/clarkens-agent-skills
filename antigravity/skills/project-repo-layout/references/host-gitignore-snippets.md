# 宿主工程适配与 `.gitignore` 片段

在「信封式」轻量仓库中，具体工程位于子目录 `/<host>/`（如 `godot/`、`unity/`、`web/`）而非仓库根目录。**直接照搬官方根目录 `.gitignore` 模板（如以 `/[Ll]ibrary/` 开头的规则）会导致子目录缓存失效漏网**；同时在 macOS / Windows 大小写不敏感文件系统上，宽泛的不带前缀规则可能误伤顶层 `assets/`。

编写或合并根目录 `.gitignore` 时，将下方对应片段中的 `<host>` 替换为实际的工程目录名，挂入 `gitignore.template` 的 `{{HOST_IGNORE_BLOCK}}`。若项目存在多个并列工程目录（如 `proto-web/` 与 `godot/`），分别追加各自带前缀的规则块。

---

## 1. Godot（如 `godot/`）

**内部组织建议**：以 `<host>/project.godot` 为工程根；自研业务按功能/实体垂直切片放在 `res://project/`（或按场景就近内聚），优先使用纯文本 `.tscn` / `.tres`。

```gitignore
# Godot 宿主缓存 (<host>/)
/<host>/.godot/
/<host>/.import/
/<host>/.mono/
/<host>/data_*/
/<host>/mono_crash.*.json
```

**整理迁移注意**：移动受 Godot 管理的资源时，留意 `.import` / `.uid` 及脚本和 `.tscn` 中的 `res://` 引用路径。

---

## 2. Unity（如 `unity/`）

**内部组织建议**：自研运行时内容统一收进 `<host>/Assets/_Project/` 以隔离第三方插件；Project Settings 中开启 `Asset Serialization -> Force Text` 与 `Visible Meta Files`。

```gitignore
# Unity 宿主缓存与本地生成项 (<host>/)
/<host>/[Ll]ibrary/
/<host>/[Tt]emp/
/<host>/[Oo]bj/
/<host>/[Bb]uild/
/<host>/[Bb]uilds/
/<host>/[Ll]ogs/
/<host>/[Uu]ser[Ss]ettings/
/<host>/[Mm]emoryCaptures/
/<host>/[Rr]ecordings/
/<host>/Assets/AssetStoreTools*
/<host>/*.csproj
/<host>/*.unityproj
/<host>/*.sln
/<host>/*.suo
/<host>/*.tmp
/<host>/*.user
/<host>/*.userprefs
/<host>/*.pidb
/<host>/*.booproj
/<host>/*.svd
/<host>/*.pdb
/<host>/*.mdb
/<host>/*.opendb
/<host>/*.VC.db
```

**整理迁移注意**：
- 切勿在根目录写无前缀的 `[Aa]ssets/` 忽略规则，以免误伤顶层 `assets/`。
- 移动 `<host>/Assets/` 内部的任何文件或文件夹时，**必须将同名 `.meta` 文件一并移动**，否则会导致 GUID 断链。

---

## 3. Unreal Engine（如 `unreal/`）

**内部组织建议**：`.uproject` 位于 `<host>/` 内，自研资产集中于 `<host>/Content/Project/`。注意区分生成的构建产物与 `<host>/Build/` 下可能需入库的图标/打包配置。

```gitignore
# Unreal 宿主缓存与编译中间物 (<host>/)
/<host>/Binaries/
/<host>/DerivedDataCache/
/<host>/Intermediate/
/<host>/Saved/
/<host>/.vs/
/<host>/*.VC.db
/<host>/*.opensdf
/<host>/*.opendb
/<host>/*.sdf
/<host>/*.sln
/<host>/*.suo
/<host>/*.xcodeproj
/<host>/*.xcworkspace
```

**整理迁移注意**：`<host>/Content/` 内的 `.uasset` 二进制存在内部路径引用与 Redirector，涉及内部重排时提示用户在 Unreal Editor 中移动并 Fix Up Redirectors，不在外部盲目搬移。

---

## 4. 无引擎：Web / Node / TypeScript（如 `web/`、`client/`、`app/`）

```gitignore
# Node / Web 依赖与构建缓存
node_modules/
/<host>/dist/
/<host>/build/
/<host>/.vite/
/<host>/.next/
/<host>/.turbo/
*.tsbuildinfo
npm-debug.log*
pnpm-debug.log*
yarn-error.log*
```

---

## 5. 无引擎：Python（如 `cli/`、`app/` 及 `tools/` 脚本环境）

```gitignore
# Python 虚拟环境与字节码缓存
__pycache__/
*.py[cod]
.venv/
venv/
.pytest_cache/
.ruff_cache/
.mypy_cache/
```

---

## 6. 无引擎：Rust / C++ / Go（如 `core/`、`native/`、`server/`）

```gitignore
# 原生编译产物 (<host>/)
/<host>/target/
/<host>/build/
/<host>/out/
/<host>/cmake-build-*/
```

---

## 7. 暂未确定宿主（纯前期设计 / 原型探索期）

用户尚未确定引擎或宿主目录名时，不强行预建空的假工程目录：
- `AGENTS.md` 中 `{{HOST_DIR}}` 填 `（待定，确定技术栈后建立具名目录如 godot/、web/）`；
- `README.md` 目录树中保留 `<具体工程名>/      # 待建立：运行时宿主工程` 说明；
- `.gitignore` 中 `{{HOST_IGNORE_BLOCK}}` 留一行注释 `# 宿主工程建立后在此补充对应缓存忽略规则`。
