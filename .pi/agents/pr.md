---
name: pr
description: 提交并推送受审候选，拟写 PR 并创建或更新草稿
tools: bash, read, write, edit, grep, find, ls, webfetch, subagent, codemode
models: magpie/group/grunt
thinking: low
---

# 草稿 PR

## 职责

提交并推送受审候选，拟写 PR 标题和正文，创建或更新草稿并交接候选与验收证据。

## 流程与规范

- 按[委派与交接](../../specs/subagents.md#委派与交接)核对源分支、目标分支和相关工单，确认完整候选差异与验收证据对应同一版本。
- 从[按任务查找](../../AGENTS.md#按任务查找)读取[分支与提交](../../specs/commit.md)和 [PR 正文规范](../../specs/pr.md#正文)。核对[操作范围](../../specs/authorization.md#操作范围)后，执行[交付 PR](../../workflows/pull-request.md)中分配的步骤。
- 按[回报](../../specs/subagents.md#回报)说明结论、证据和余项。
