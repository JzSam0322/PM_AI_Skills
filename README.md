# PM_AI_Skills

产品经理的 AI 技能仓库。

## Tutorial Video

> GitHub README 不稳定支持仓库内 MP4 的内嵌播放器，因此这里使用可直接渲染的 GIF 预览。点击预览图可打开完整 MP4 教程。

[![AIPMSKILL 可交互原型教程预览](./media/aipm-skill-interactive-prd-preview.gif)](./media/aipm-skill-interactive-prd-tutorial.mp4)

[打开完整教程视频：AIPMSKILL 可交互原型教程 MP4](./media/aipm-skill-interactive-prd-tutorial.mp4)

## Text Walkthrough

这个 Skill 的目标是把产品经理的粗略想法、截图、Markdown PRD 或业务需求，转成一套可以被继续编辑和评审的可交互 PRD 产物。它不是单纯生成一份静态文档，而是先帮助你确认产品逻辑，再生成 HTML 原型，最后把原型中的关键交互点反向整理成 PRD 标注。

典型使用流程：

1. **安装 Skill**
   将仓库中的 `skills/visual-pm-workflow` 同步到本地 Codex skills 目录。安装后，在 Codex 中描述你的产品需求，或直接提供截图、参考页面、已有 PRD。

2. **澄清需求与业务逻辑**
   Skill 会先追问业务目标、核心用户、主要路径、权限/校验/异常等隐藏规则，并输出一份 `Logic Snapshot`。这一步用于确保后续原型和 PRD 不会只停留在界面层。

3. **生成高保真 HTML 原型**
   在确认逻辑后，Skill 会生成可打开、可点击的 HTML 原型。对于后台、表格、配置类页面，它会优先使用清晰的字段筛选、文本操作按钮和明确的页面级/记录级操作分区。

4. **生成可交互 PRD**
   Skill 会读取原型，把按钮、表单、筛选器、弹窗、抽屉、状态流转等关键节点转成标注点和功能逻辑卡片。最终输出一个单文件 HTML PRD：左侧是原型，右侧是可编辑 PRD 文档。

5. **在 PRD 中继续维护**
   你可以手动新增标注点或区域标注，拖拽手动标注点调整位置，编辑全局 PRD 文本和每个标注点下的功能逻辑卡片。切换页面或打开弹窗时，标注点会自动只显示当前页面或当前弹窗相关内容。

6. **导出只读 HTML**
   当 PRD 修订完成后，点击页面内的“导出只读 HTML”。导出前会弹出版本日志窗口，汇总本次新增/删除标注、功能逻辑卡片修改、全局 PRD 内容修改等关键变更；导出的只读文件会保留版本记录，方便评审和归档。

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
- `media/aipm-skill-interactive-prd-tutorial.mp4`: Skill 使用教程视频。
- `media/aipm-skill-interactive-prd-preview.gif`: README 中可直接渲染的教程预览动图。
