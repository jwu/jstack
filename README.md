# jstack

jstack 汇集 jwu 在各个项目中使用的开发规范、模板和工作流程。这里介绍如何在 Pi 和 Herdr Core 中协调多个 Agent，从提出改动、分工和评审，到提交 PR 和核对交付结果。

## 从哪里开始

| 你想做什么 | 从这里读起 |
| --- | --- |
| 提出一项改进，判断是否需要建单 | [工单分级](specs/tickets.md#复杂度等级)和 [Issue 模板](specs/tickets.md#正文模板) |
| 看一次改动如何从提议走到验收 | [交接规则的改动示例](docs/change-example.md) |
| 让当前会话协调多个 Agent | 在 Pi 中输入 `/skill:lead`，可在命令后附上任务。[Lead 编排](.agents/skills/lead/SKILL.md) |
| 和 Agent 一起修改仓库 | [角色分工](specs/subagents.md#角色)和[修改与评审](workflows/change.md) |
| 评审 PR，决定是否合并 | [PR 正文](specs/pr.md#正文)和[合入条件](specs/pr.md#合入条件) |
| 编写、审查或重构代码 | [编码指南](.agents/skills/coding-guidelines/SKILL.md) |
| 查中文写法或标点 | [文风](specs/writing/style.md) |

## 提交与发版

新克隆使用 Python 3.9 或更高版本。在仓库根目录执行以下命令启用[提交审核](specs/commit.md#提交审核)并运行测试。已有自定义 Git 钩子时，先核对原配置，避免覆盖。

```sh
git config --local core.hooksPath .githooks
python3 -B -m unittest discover -s tests
```

按[版本与发布](specs/release.md)选择版本号，按[发布版本](workflows/release.md)预览说明和核对发布结果。

## 内容放在哪里

- [specs/](specs/) 定义规则、判据和模板。
- [workflows/](workflows/) 按任务列出操作顺序和分工。
- [docs/](docs/) 用实例和背景资料解释细节，含[写作规范的来源与许可](docs/writing-sources.md)。

[AGENTS.md](AGENTS.md) 是 Agent 的工作入口。
