# 任务台账与 CLI 操作

从 [团队配置](configuration.md) 或用户给的链接确定 `BASE_TOKEN`、`TABLE_ID` 和视图。示例中的字段与状态名为默认值，使用时按 `task_fields` 和 `task_statuses` 映射。已有获授权的 CLI profile 时，通常只需在示例命令加 `--profile`。使用 `lark-cli auth status` 核对操作身份和权限。

## 查任务

```bash
lark-cli base +field-list --as user --base-token "$BASE_TOKEN" --table-id "$TABLE_ID"
lark-cli base +view-list --as user --base-token "$BASE_TOKEN" --table-id "$TABLE_ID"
lark-cli base +record-list --as user --base-token "$BASE_TOKEN" --table-id "$TABLE_ID" \
  --view-id "$VIEW_ID" --field-id '标题' --field-id '任务状态' \
  --field-id '承接部门' --field-id '负责人' --format json --limit 50
```

- 已知记录 ID 用 `+record-get --record-id "$RECORD_ID"`。只有标题用 `+record-search --keyword "$KEYWORD" --search-field '标题'`。沿用相同的 Base、表和身份参数。
- 有配置的视图时优先使用，可用 `+view-get-filter` 核对范围。没有合适视图时按任务状态、人员、部门或日期筛选。完整查询在 `has_more` 为真时用 `--offset` 传 `next_offset` 续页。根据返回的字段顺序和记录 ID 解读 JSON。
- 结果链接使用实际 Base URL，并附 `table`、`view`、`record` 查询参数。需要保留已有 URL 参数时，用 URL 工具合并。

## 提单、派单和验收

- 通过 `+form-detail --share-token "$FORM_SHARE_TOKEN" --as user` 核对已发布表单的实际题目、字段类型和必填项。提交使用 `+form-submit --share-token "$FORM_SHARE_TOKEN" --as user --json "$FORM_PAYLOAD" --yes`，提交体顶层使用 `fields`。依用户请求和表单规则填写标题、承接部门、负责人、优先级、截止时间或内部说明。通过回执或台账记录核对结果。团队未配置表单且明确要求直接登记时，按实际台账字段创建记录。
- 修改记录用 `+record-upsert --record-id "$RECORD_ID" --json "$CHANGED_FIELDS"`，附相同 Base、表和身份参数。更新体顶层直接使用字段映射，单选值如 `["执行中"]`，人员值如 `[{"id":"ou_example"}]`。先解析有效人员与可写字段。创建记录时才省略 `--record-id`。
- 交给部门接单时按任务要求进入「待接单」。提交验收前核对验收人和交付依据。通过后核对最终状态及团队使用的验收标记。按用户时区理解相对日期。
- 工作流提醒由各团队配置。出现派单或提醒异常时，先核对实际人员、状态和部门路由，可用 `+workflow-list` 与 `+workflow-get` 核对工作流配置和启用情况。

## 任务线程

用多维表格的记录详情查看评论、关注和字段变更历史。若团队配置了「查看线程」按钮，也可用它打开记录详情。查询字段变更用 `base +record-history-list --record-id "$RECORD_ID"` 并附 Base、表和身份参数。读写评论、角色 @ 和跟进流程见 [任务线程与通知](collaboration.md)。
