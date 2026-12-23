# Agent 工作入口

本仓库维护 Agent 运营规范、流程和参考文档，默认用简体中文协作。仓库用途和面向人的入口见 [README.md](README.md)。先确认用户要的是调研、草稿、本地改动还是远端交付。按[授权范围](specs/authorization.md#操作范围)确定本次工作在哪一步结束。

## 按任务查找

| 任务 | 流程与依据 |
| --- | --- |
| 用户调用 `/skill:lead` | 按 [Lead 编排](.agents/skills/lead/SKILL.md)协调任务和验收 |
| 定位规则或准备委派 | 查找对应任务的正文，按[角色与交接](specs/subagents.md)分工 |
| 澄清需求、拆分或提交 Issue | [整理工单](workflows/issue.md)、[工单规范](specs/tickets.md) |
| 编辑、检查、交审或退修 | [修改与评审](workflows/change.md)、[交审与复审](specs/subagents.md#交审与复审) |
| 创建或更新 PR | [交付 PR](workflows/pull-request.md)、[分支与提交](specs/commit.md)、[PR 规范](specs/pr.md) |
| 合入、复验或结案 | [合入与结案](workflows/merge.md)、[版本与授权](specs/authorization.md#版本与授权) |
| 审核提交、准备或发布版本 | [提交审核](specs/commit.md#提交审核)、[发布版本](workflows/release.md)、[版本与发布](specs/release.md) |
| 写评论或向用户交付结果 | [评论与汇报](specs/comments.md) |

## 编辑与检查

- 写入前查看当前分支和工作区，保留已有改动。按[分层定义](specs/authoring.md#分层定义)定位规则、流程和示例。
- 新写文字遵循[文风](specs/writing/style.md)。改名或移动章节时一并修正引用。
- 交付前按[维护与自查](specs/authoring.md#维护与自查)核对本次差异。报告实际检查结果，区分自查、独立评审和人工验收。
