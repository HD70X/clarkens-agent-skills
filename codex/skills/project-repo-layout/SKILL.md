---
name: project-repo-layout
description: 为游戏、Web、CLI 等轻量单仓项目创建目录骨架、Git 基础文件、共享 AGENTS.md 和 docs/now.md，也可为已有工程补齐这些入口。适用于开工搭建或补基础文件。
---

# 创建轻量项目仓库

核对用户指定的目标或当前工作区、上级项目说明、Git 根和现有文件。已有 Git 时检查 `git status --short`。目标含独立子仓或位于另一个 Git 仓库内时，先确认操作边界，避免创建嵌套仓库。只问方案时给出目录建议。

## 创建骨架

- 新项目创建 `assets/`、`docs/`、`tools/`、`references/`，以及本地的 `tmp/candidates/`、`tmp/scratch/`、`tmp/builds/`。需要随 Git 保留的空目录用 `.gitkeep`，`tmp/` 整体忽略。
- 技术栈已知时，按项目约定建立具名工程目录，例如 `godot/`、`unreal/`、`web/` 或 `cli/`。用户已选目录时沿用。技术栈待定时让工程位置待定。项目生成器和应用代码属于另行请求的工作。
- 工程目录放代码、配置和引擎实际消费的资源。`assets/` 放可编辑母版、定稿素材和授权说明。有同步流程时从母版生成工程内的运行时产物，直接使用的资源可以保有一份权威副本。`references/` 放仅供人查阅的外部资料，正式使用的素材核对授权并记录来源。

## 写入与复核

1. 从 `assets/starter/` 取 `README.md.template`、`AGENTS.md.template`、`now.md.template`、`gitignore.template`、`gitattributes.template`，分别生成 `README.md`、`AGENTS.md`、`docs/now.md`、`.gitignore`、`.gitattributes`。填写实际名称、工程位置、已知启动和验证方式，以及可接手的下一步。未知命令省略或标为待补。目录说明和链接只列实际内容。按[工程忽略规则](references/host-gitignore-snippets.md)适配已知工具链。
2. 已有工程保留其根目录、元数据、命令和当前改动，按用户要求补缺。复用职责相同的目录和已有交接入口。仓库根已有 Unity `Assets/` 时，新增美术母版目录应选不同名称，避免大小写冲突。已有 README、AGENTS 和 Git 规则采用局部合并，保留规则顺序与例外。若有 `AGENTS.override.md`，核对 Codex 实际读取的入口并告知用户。已有 Git 项目添加文本属性前先核对归一化影响。批量归档或迁移工程另定范围。
3. 默认交付文件和目录。明确要求初始化本地 Git 时才运行 `git init`。创建远端、提交及推送各按用户授权执行。CI、LFS 或开源许可按明确需要配置。
4. 确认目录、模板替换和链接准确。已有 Git 时用 `git check-ignore --no-index` 分别核对临时路径、工程缓存和应入库样例，另用 `git ls-files` 确认跟踪状态。若新规则匹配已跟踪的文件，报告路径并保留索引。目标尚未初始化 Git 时检查忽略规则，避免为验证而建仓。交付时给出实际工程路径、协作入口和 Git 初始化状态。
