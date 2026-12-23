# 发布版本

准备预发布、正式发布或补发缺失的 GitHub Release 时，按此流程处理。

1. **选定候选**。`lead` 按[版本号](../specs/release.md#版本号)提出版本建议。`worker` 获取远端主分支和标签，核对本地候选、已有标签及 GitHub Release。已有发布记录时先核对结果，避免重复创建。
2. **准备说明**。`worker` 按[发布命令](../specs/release.md#发布命令)预览变更，运行仓库测试。`reviewer` 按[发布条件](../specs/release.md#发布条件)核对说明、候选和验收证据。发现缺口时返回[修改与评审](change.md)。
3. **核对授权**。`lead` 向用户提供版本、完整提交 SHA、变更说明和验证结果。取得[发版授权](../specs/authorization.md#发版授权)后交给 `worker` 执行。
4. **发布并复验**。`worker` 执行[发布命令](../specs/release.md#发布命令)，核对标签、发布状态和线上正文。若只推送了标签，先确认同一提交仍满足[发布条件](../specs/release.md#发布条件)且 Release 缺失，再用原命令补发。候选变化时回到步骤 1。
5. **交付结果**。`lead` 按[汇报要求](../specs/comments.md#向用户汇报)给出版本、提交、Release 链接和未完成事项。
