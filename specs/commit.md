# 分支与提交

## 分支

任务分支从目标分支切出，默认目标为 `main`。有工单时用 `<类型>/<工单号>-<主题>`，无工单时用 `<类型>/<主题>`。主题用小写英文和数字，单词间用连字符。

新增能力用 `feat/`，修复缺陷用 `fix/`，文档和日常维护用 `chore/`。例如 `fix/18-review-link`、`chore/writing-examples`。

## 提交消息

提交和 PR 标题采用 Conventional Commits 格式 `type(scope): 中文描述`。每个提交聚焦一个目标。描述以动作开头，写明结果，末尾省略句号。

| type | 用途 | 示例 |
| --- | --- | --- |
| `feat` | 新增规则或流程能力 | `feat(specs): 增加评审版本核对规则` |
| `fix` | 修正错误、矛盾或失效步骤 | `fix(workflows): 修正退修后的交审顺序` |
| `docs` | 补充说明或修订文字，操作要求不变 | `docs(writing): 补充中英文混排示例` |
| `refactor` | 调整组织结构，规则含义不变 | `refactor(specs): 合并重复的交接条款` |
| `chore` | 其他日常维护 | `chore(docs): 更新上游许可链接` |

scope 按主要职责选择。写作规范用 `writing`，其余规范用 `specs`，流程用 `workflows`，参考文档用 `docs`，`README.md` 用 `readme`，`AGENTS.md` 和 Lead 编排用 `agents`。角色文件用 `agents`，Git 钩子、检查脚本和自动化配置用 `tools`。配套更新的示例和导航跟随主改动。

## 提交审核

- [启用钩子](../README.md#提交与发版)后，`pre-commit` 对暂存差异运行 `git diff --cached --check`，检查空白错误和冲突标记。`commit-msg` 核对类型、范围、分隔符、中文描述和句末句号。Git 自动生成的合并标题可保留。
- [PR 检查](../.github/workflows/commits.yml)核对 PR 标题、分支新增的每个非合并提交和合并后的整体差异。本地可用 `python3 scripts/check_commit.py --range origin/main HEAD` 复核尚未进入主分支的提交。
- `reviewer` 按[交审与复审](subagents.md#交审与复审)核对实际差异，判断每个提交是否聚焦一个目标、标题是否准确、验收证据是否对应候选。自动检查通过只记录为检查结果。
