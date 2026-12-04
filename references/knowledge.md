# 知识库入口与 CLI 操作

从 [团队配置](configuration.md) 或用户提供的链接定位知识表、视图和保存表单。示例使用默认字段名，遇到差异按 `knowledge_fields` 映射。

## 保存资料

明确要保存的内容和来源，对相近标题先检索，确认是新条目还是更新。配置了保存表单时，用 `base +form-detail` 核对题目、必填项和分类选项，再用 `base +form-submit` 提交，提交体顶层使用 `fields`。概括正文，按需填写摘要、关键词和来源链接。从任务沉淀时将原任务链接作为来源。更新已有资料时先读记录，修改用户要求的字段并回读。

## 检索资料

用当前获授权身份检索，范围以其在知识库的可访问记录为准。按需检索标题、摘要、关键词和内容。有多个候选时结合分类、时间和来源判断。

```bash
lark-cli base +record-search --as user --base-token "$BASE_TOKEN" --table-id "$KNOWLEDGE_TABLE_ID" \
  --keyword "$KEYWORD" --search-field '标题' --search-field '摘要' \
  --search-field '关键词' --search-field '内容' --field-id '标题' --field-id '分类' \
  --field-id '摘要' --field-id '来源链接' --format json --limit 20
```

按需用 `+record-get --record-id "$RECORD_ID"` 回读正文，沿用目标和身份参数。回答时附可核对的飞书知识记录链接。
