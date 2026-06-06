# PM_AI_Skills

产品经理的 AI 技能仓库。

## Skills

- `skills/visual-pm-workflow`: Visual-first PM workflow，用于把粗略产品想法、截图或需求转成业务逻辑快照、高保真 HTML 原型、可编辑 PRD 标注、Mermaid 流程和最终单文件交互式 PRD。

## Install Locally

把仓库中的 skill 同步到本地 Codex skills 目录：

```bash
mkdir -p ~/.codex/skills
rsync -av --delete skills/visual-pm-workflow/ ~/.codex/skills/visual-pm-workflow/
```

## Included Files

- `SKILL.md`: skill 入口说明和触发规则。
- `references/workflow.md`: 详细 schema、prompt、标注写法和 QA checklist。
- `assets/interactive-prd-template.html`: 交互式 PRD 单文件模板。
- `scripts/build_interactive_prd.py`: 将 prototype HTML 和 spec JSON 合成为最终 PRD HTML。
- `agents/openai.yaml`: agent 配置参考。
