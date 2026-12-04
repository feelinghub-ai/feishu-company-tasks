# 飞书协作与知识库

用 Codex 和 `lark-cli` 在飞书多维表格里处理团队任务与知识。支持提单、派单、催办、阻塞求助、返工复验和任务线程评论，可按负责人、提单人、接单联系人及验收人进行原生 @。

## 安装

1. 安装并配置 [飞书官方 CLI](https://github.com/larksuite/cli)。在计划操作的身份下运行 `lark-cli auth status` 检查登录情况。使用评论示例还需要 `jq`。
2. 将技能克隆到 Codex 技能目录。若同名技能已经存在，请先在独立目录检出并核对要使用的版本。

   ```bash
   mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
   git clone https://github.com/feelinghub-ai/feishu-company-tasks.git \
     "${CODEX_HOME:-$HOME/.codex}/skills/feishu-collaboration-and-knowledge"
   ```

3. 在技能目录中将 `config.example.yaml` 复制为 `config.local.yaml`，填入你可访问的 Base 和所需表单、表或视图。字段、状态和权限见 [飞书配置说明](references/configuration.md)。本地配置已加入 `.gitignore`。
4. 在 Codex 中调用 `$feishu-collaboration-and-knowledge`。

从 1.x 升级时，可把原技能的 `config.local.yaml` 复制到新技能目录，并将常用提示词里的调用名更新为 `$feishu-collaboration-and-knowledge`。

## 使用示例

- `$feishu-collaboration-and-knowledge 查看本部门待接单的任务。`
- `$feishu-collaboration-and-knowledge 在这条任务下评论并 @ 负责人，请他今天下班前补验收截图。<任务链接>`
- `$feishu-collaboration-and-knowledge 帮我在知识库找跨部门协作的操作指南。`
- `$feishu-collaboration-and-knowledge 把这条任务的处理结论保存到知识库，并附任务链接。<任务链接>`

评论、提醒和数据更新在当前飞书身份具备相应权限时执行。Base 表单、提醒工作流和知识表由各团队配置。

## 参与贡献

提交、PR 校验和 SkillHub CN 发布流程见 [贡献指南](CONTRIBUTING.md)。

## 许可证

[MIT](LICENSE.txt)
