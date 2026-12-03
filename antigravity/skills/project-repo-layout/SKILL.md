---
name: project-repo-layout
description: 按轻量化六目录标准（AGENTS.md、<具体工程名>/、assets/、docs/、tools/、references/、tmp/）为简单单仓项目自动创建目录骨架、README 与 Git 忽略文件，或对现有混乱仓库进行盘点归位与规范化整理。触发词包括：初始化项目目录、创建仓库骨架、建仓、整理现有仓库、按标准整理项目文件夹、规范仓库结构等。
---

# 轻量项目仓库搭建与整理（Antigravity）

面向独立开发与轻量单仓库项目，建立并维护**「顶层信封化 + 具象工程目录 + 五大功能目录」**结构，让引擎/代码宿主、自有资产真值、外部参考与 AI 临时产物边界清晰。

## 标准目录契约

```text
repo-root/
├── AGENTS.md           # <100行：向 AI 声明目录边界、唯一真值流向与硬性禁令
├── README.md           # 项目说明、目录导航与快速开始
├── .gitignore          # 忽略 /tmp/、系统/环境文件及限定到 <具体工程名>/ 的宿主缓存
├── .gitattributes      # 基础文本换行规范
├── <具体工程名>/        # 如 godot/、unity/、web/、cli/ —— 纯运行时宿主，仅接收导出后的干净资源
├── assets/             # 自有真值库：可编辑母版(.psd/.blend)、定稿资源、画风包(_style/)、CREDITS.md 授权记录、manifest.json
├── docs/               # 认知与记忆：设计文档、架构决策 + 常驻轻量进度板 docs/now.md
├── tools/              # 自动化管线：格式转换、向工程目录同步资源、命名/架构检查脚本
├── references/         # 外部只读库：Moodboard、竞品拆解、技术参考（严禁工程代码或构建直接引用）
└── tmp/                # 本地沙盒(Git忽略)：candidates/(抽卡候选)、scratch/(AI草稿/截图)、builds/(构建包)
```

---

## 第一步：盘点现状与判定模式

动手前先探测目标根目录（默认当前工作区，或用户指定路径）：

1. 检查顶层文件与目录列表；若存在 Git，运行 `git rev-parse --show-toplevel` 与 `git status --short` 确认仓库根边界和未提交改动，并检查是否存在嵌套 `.git` 子仓库。
2. 按实际诉求进入对应模式：
   - **仅评估诊断**：用户只问“怎么改/合不合理”时，只读输出目录映射方案，不改动文件。
   - **模式 A（新建/初始化简单项目）**：目标为空目录，或仅有零星初始文件、尚无工程骨架。
   - **模式 B（整理现有仓库）**：已有代码、资产、文档或工程目录，需按本标准归位与补齐基础文件。
3. **多仓库边界拦截**：若检测到目录下包含多个独立 `.git` 子仓库，或用户明确要做大型多仓拆分，先说明本标准针对单仓轻量项目，确认是否按“轻量母仓（外层只管全局工作文件，`.gitignore` 忽略子仓）”处理，切勿把多个独立子仓强塞进单仓模板。

---

## 模式 A：新建简单项目目录

1. **确认 `<具体工程名>` 与宿主类型**
   - 用户已指明工程目录名或技术栈（如 `godot/`、`unity/`、`web/`、`cli/`）时直接采用。
   - 用户明确表示“暂未定引擎/先搭通用骨架”时，不预建空工程目录，按 [host-gitignore-snippets.md](references/host-gitignore-snippets.md) 第 7 节写入占位说明。
   - 宿主命名不明确且需要创建工程目录时，用 `ask_question`（或简短一句话）确认工程文件夹名与技术栈后再创建。

2. **创建目录骨架**
   - 创建 `assets/`、`docs/`、`tools/`、`references/` 及已确认的 `<具体工程名>/`。
   - 为尚无实际文件的入库空目录（`assets/`、`tools/`、`references/`，以及空的 `<具体工程名>/`）各放入空的 `.gitkeep`，确保克隆后结构可见。`docs/` 因自带 `docs/now.md` 无需 `.gitkeep`。
   - 在本地创建 `tmp/candidates/`、`tmp/scratch/`、`tmp/builds/`，**不放 `.gitkeep`**，保持 `tmp/` 完全不被 Git 跟踪。

3. **写入根目录基础文件与 `docs/now.md`**
   读取本 Skill 下的 [`assets/starter/`](assets/starter/) 模板并结合 [host-gitignore-snippets.md](references/host-gitignore-snippets.md) 渲染写入：
   - `README.md`（源自 `README.md.template`）：填入项目名、已知简介与实际目录树；未知的启动命令留简洁占位，不编造命令。
   - `.gitignore`（源自 `gitignore.template`）：保留 `/tmp/`、系统与 `.env` 规则，并嵌入带 `/<具体工程名>/` 路径前缀的宿主忽略块（若包含 Python 工具脚本，一并补入 Python 缓存忽略）。
   - `.gitattributes`（源自 `gitattributes.template`）：写入基础换行规范。
   - `AGENTS.md`（源自 `AGENTS.md.template`）：替换实际宿主路径与已知命令，**总行数严控在 100 行以内**。
   - `docs/now.md`（源自 `now.md.template`）：填入当前日期、初始目标与下一步待办。

4. **可选 Git 初始化**
   - 目录尚无 `.git` 且用户请求中包含“建仓 / 初始化 Git”语义时，执行 `git init`。
   - **未经用户明确要求，不自动执行 `git commit`、`git push` 或创建远端仓库。**

---

## 模式 B：整理现有仓库

1. **只读盘点与分类映射**
   先用 `read_file` 阅读现有 `README.md`、`AGENTS.md`、`.gitignore` 及构建/工程配置，将杂散文件与目录按实际用途映射：
   - 运行时代码、引擎配置与仅宿主消费的资源 → `<具体工程名>/`
   - 可编辑母版（`.psd`/`.blend` 等）、通用定稿素材、画风包（收进 `assets/_style/`）、**已被项目正式采用素材的来源与授权说明（收进 `assets/CREDITS.md`）** → `assets/`
   - 设计文档、开发笔记、决策记录 → `docs/`（保留既有文档，补齐或整合 `docs/now.md`）
   - 可复用的转换、同步、打包、检查脚本 → `tools/`
   - 外部灵感图、竞品拆解、未直接入工程的技术参考 → `references/`
   - AI 生成候选稿、一次性探针脚本/报错日志/截图、可重建的构建输出 → 分别归入 `tmp/candidates/`、`tmp/scratch/`、`tmp/builds/`

2. **安全护栏（触发以下任一情况必须先展示迁移清单等用户确认，其余低风险整理可直接执行）**
   - **根目录即引擎工程根**：例如仓库根目录直接放着 `project.godot`、Unity `Assets/` + `ProjectSettings/`、Unreal `.uproject` 或复杂打包配置。将其整体下移进 `<具体工程名>/` 会改变 IDE 打开路径、CI 配置和相对引用——先列出拟定的 `<具体工程名>/` 及受影响配置，确认后再搬迁。
   - **引擎内部受管资源**：移动 Unity 资源必须连同同名 `.meta` 成对移动；Unreal `.uasset` 或强耦合路径无法在外部安全验证时，保留原位并在报告中说明编辑器内迁移步骤。
   - **分类绝不等于删除**：整理过程中**严禁擅自删除任何过程稿、旧输出或未跟踪素材**，一律归置到 `tmp/` 对应子目录。若某文件此前已被 Git 跟踪（`git ls-files`），移入被忽略的 `tmp/` 前须单独列出并询问是否从 Git 索引移除（`git rm --cached`）。

3. **执行迁移与增量补齐基础文件**
   - 已跟踪文件优先使用 `git mv` 保留历史，同步修正 `README.md`、文档与 `tools/` 脚本中的相对路径引用。
   - **保护性更新根文件**：
     - 已有 `README.md` 时保留原有项目介绍、徽章与运行指南，仅新增或更新目录结构说明与 `docs/now.md` / `AGENTS.md` 入口。
     - 已有 `.gitignore` 时保留原有有效规则与例外项，增量补齐 `/tmp/` 及带 `/<具体工程名>/` 前缀的宿主忽略项（参考 [host-gitignore-snippets.md](references/host-gitignore-snippets.md)）。
     - 新建或合并更新 `AGENTS.md`（严控 `<100` 行，如实反映整理后的宿主目录名与已有命令）及 `docs/now.md`。

---

## 收尾校验与交付

每次执行搭建或整理后，完成以下自检再交付：

1. **模板与行数检查**：确认所有生成文件中无残留的 `{{...}}` 占位符，且 `AGENTS.md` 总行数 `< 100` 行。
2. **Git 忽略双向验证**（存在 `.git` 时必跑）：
   - 运行 `git check-ignore -v tmp/scratch/_probe` 确认 `tmp/` 已被忽略；
   - 运行 `git check-ignore -v AGENTS.md README.md docs/now.md assets/.gitkeep`（或 `assets/` 下实际文件）确认正式路径**未被误忽略**（防止大小写不敏感系统上宿主规则误伤 `assets/`）。
3. **工程可用性验证**：若整理移动了已有代码或脚本且仓库存在轻量检查/测试命令，运行一次确认路径未断链。
4. **简明交付**：汇总本次新建/移动的目录与文件、保留未动的注意事项（如有），并给出 [`AGENTS.md`]、[`README.md`]、[`.gitignore`] 与 [`docs/now.md`] 的可点击 `file://` 链接。
