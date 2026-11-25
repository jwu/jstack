# jstack

jstack 是 jwu 从各个项目中抽取出来的开发经验、模板、流程和规范。

整体参考 [pstack](https://github.com/cursor/plugins/tree/main/pstack)，用自己的工具链实现：pi、Herdr Core（`hc`）、pi-herdr-agents 等 pi 插件，以及挑选的 CLI 工具。

## 怎么用

在 Herdr Core 的 Pi 会话里用 `/skill:jwu-mode <任务>` 开始。收到它的会话是**主脑**：和人对话，理解设计意图，把任务派发下去实施，回收并验收结果。

## 三种项目

主脑按项目的情况选做法：

| 项目情况 | 主脑怎么做 |
|---|---|
| 没有流程规范、规范比较简单，或者是新项目 | 按 jstack 的流程干活。人提出需求时，再为这个项目制定流程 |
| 项目有类似主脑这样的 agent 主管 | 和主管沟通，在两者之间派发任务、回收和验收 |
| 有流程规范，但没有这样的主管 | 配一个主管派到项目里执行 |

方向是每个项目都有自己的主管，人和主脑与它沟通。主脑和主管之间怎么派发、回收和验收，还在摸索实践。

## 目录

| 路径 | 内容 |
|---|---|
| `skills/jwu-mode/` | 主脑的入口 skill |
| `agents/` | jstack 自带的 agent profile。已有 scout、worker、coder，reviewer 和 pr 待补 |
| `docs/autonomy-and-gates.md` | 自主级别与人工闸门 |
