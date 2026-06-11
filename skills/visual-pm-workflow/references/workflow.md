# Visual PM Workflow Reference

## Spec JSON Shape

Use this shape with `scripts/build_interactive_prd.py`:

```json
{
  "title": "智能客服配置 PRD",
  "global": {
    "background": "为什么要做，以及当前业务痛点。",
    "goals": "业务目标、成功指标、范围边界。",
    "journey": "用户从进入页面到完成任务的主路径。",
    "mermaid": "flowchart TD\n  A[进入页面] --> B[配置规则] --> C[保存并生效]"
  },
  "annotations": [
    {
      "id": "save-rule",
      "label": "保存规则",
      "type": "point",
      "x": 73,
      "y": 88,
      "pageLabel": "设置页",
      "selectorHint": "button: 保存",
      "logicCards": [
        {
          "type": "feature",
          "title": "功能说明",
          "content": "说明用户点击保存后的业务目标、触发条件、校验规则、成功/失败反馈。"
        },
        {
          "type": "fields",
          "title": "字段说明",
          "content": "用中文描述页面字段和业务含义，例如：配置版本：用于避免多人同时保存时互相覆盖；欢迎语：买家进线时看到的文案；猜你想问：买家侧展示的问题入口列表。"
        },
        {
          "type": "api",
          "title": "接口/数据",
          "content": "说明接口路径、方法、入参、出参、错误码和刷新策略。"
        }
      ]
    }
  ]
}
```

Use `point` annotations for single controls and `region` annotations for panels or grouped areas. `x` and `y` are percentages from the top-left of the full prototype document, not the outer viewer viewport. For `region`, also provide `w` and `h` percentages. Region outlines are hidden by default and are shown only after the user clicks the related numbered marker. Region outlines are pointer-transparent and must not block clicking elements inside the prototype.

For multi-page prototypes, add `pageId` or `pageLabel` to every page-specific annotation. Leave both empty only for global annotations, or set `allPages: true`. The template detects common active-page signals such as URL `view`, `#switcher button.active`, `.view-switcher button.active`, `[data-view].active`, `[data-page].active`, and `[aria-current="page"]`.

Every annotation should maintain only the logic cards that are needed:

- `feature`: user action, business goal, validation, success/failure state.
- `fields`: Chinese business field descriptions, required rules, enum meanings, and display rules. Avoid raw-only code/backend names.
- `rules`: permissions, state transitions, data sync, quotas, priority, or AI/RAG rules.
- `defaults`: default values, empty/loading/disabled states, and initialization rules. Omit when the function has no meaningful default state.
- `api`: frontend/backend interface, method, parameters, response, error codes, refresh strategy, or data-table mapping.
- `exceptions`: timeout, no permission, no result, partial success, duplicate submit, model/RAG failure, or fallback logic.

For backward compatibility, legacy `requirement`, `fields`, `defaults`, `api`, or `prd` values are allowed and will be migrated into logic cards by the template. New specs should use `logicCards`.

## Requirement Questions

Use open questions first, then converge:

- What exact user and scenario should this solve first?
- What is the user's first action, main decision point, and success ending?
- Which rules are invisible in the UI: permission, approval, data sync, quota, billing, AI fallback, audit, or risk control?
- What data is created, updated, deleted, imported, exported, or sent to another system?
- Which states must the prototype show: empty, loading, error, partial success, disabled, pending approval, conflict?
- Which reference product, screenshot, or visual density should the prototype follow?

## Figma AI Prompt Format

```text
[Design System & Style]
...

[Layout Structure]
...

[Core Components]
...

[User Flow in View]
...
```

Make the prompt describe visible product state, not generic marketing language.

## Annotation Writing Rules

For every PRD-worthy UI element, write point or region annotations with optional logic cards:

- 功能说明
- 字段说明
- 业务规则
- 默认/空状态
- 接口/数据
- 异常与兜底

Keep labels short because labels appear inside numbered markers and in the PRD document. Put detailed PRD content into logic cards. Prefer precise implementation-facing text over generic descriptions, but keep field cards readable to PMs by using Chinese business field descriptions. Do not force cards that do not apply.

For management console tables, use the table interaction baseline in both prototypes and annotations: operation columns use text buttons such as `查看详情`, `编辑`, `删除`, `导出`, `启用`, or `停用` instead of symbol-only controls. Default filters should cover every meaningful displayed table field with a separate control per field. Do not merge multiple columns into one shared keyword box such as `编号 / 问题 / 回答内容`. Use individual input boxes for identifiers, names, summaries, questions, answers, contacts, and remarks; use select boxes for category, type, status, or authorization fields; use start/end date controls for created, updated, uploaded, or last-active time fields. Do not create filters for pure operation columns.

For table pages, separate page-level tools from table-data operations. Page-level tools that are not tied to selected rows or table records, such as `上传`, `导入`, and `下载模板`, should sit in the same row as the page's segmented/tab control and align to the right. Table-data operations such as `新增`, `AI生成`, `批量导出`, and `刷新` should sit on a separate row directly below the filter controls and align to the left. The filter row should contain field controls plus `查询` and `重置` only.

## Interactive HTML Requirements

The final HTML should be understandable to both PMs and reviewers:

- The prototype should scale to fit the available left-side canvas width, not appear in a small fixed preview box and not require horizontal scrolling.
- A global hide/show annotations button should hide and restore all numbered markers and visible region ranges.
- Marker and region overlays must be injected inside the prototype iframe/document so they scroll together with the prototype content.
- When a prototype tab/page changes, page-scoped annotations from the previous page should disappear and matching annotations for the new active page should appear.
- If localStorage already contains older annotations, the viewer should migrate missing `pageId`, `pageLabel`, and `allPages` from the initial spec by matching annotation ids before rendering markers.
- If localStorage already contains older annotation content, the viewer should migrate legacy `需求 / 字段 / 默认值 / 接口` data into logic cards by matching annotation ids, while preserving user-edited cards.
- Marker overlays must not block normal clicking inside the prototype. Only the small numbered marker itself should capture clicks. Region outlines must never capture clicks.
- Viewers can click numbered markers to route the right PRD document to the corresponding section.
- PMs can switch to point annotation mode and add numbered markers without editing code.
- PMs can switch to region annotation mode and drag inside the prototype to create a region. The region should stay hidden until its marker is selected.
- PMs can clear all point and region annotations with one confirmed action. Clearing annotations should immediately persist and leave global PRD content intact.
- PMs can edit global PRD text and each marker's needed logic cards directly in the browser. Mermaid remains a source textarea.
- PMs can add, retitle, change type, edit, and delete logic cards per marker. Annotation deletion and logic-card deletion require a second confirmation before content is removed. A marker may omit defaults, API, or exception cards when they are not relevant.
- Visible document titles and exports should strip the suffix `（逻辑卡片版）` or `(逻辑卡片版)` when it appears in source specs.
- The header metadata line under the title should expose an editable product-manager name and an automatically refreshed modified time.
- Copilot rich-text fields should auto-grow to fit their content height so long PRD content does not require scrolling inside tiny fields.
- PRD rich-text fields, except Mermaid source, should provide visual formatting controls for undo, bold, unordered lists, and ordered lists. Toolbar actions apply real visible formatting in the page, do not insert Markdown syntax, and trigger localStorage persistence.
- The page should save to localStorage so accidental refreshes do not lose edits.
- Export Markdown should be readable as a standalone PRD.
- Export JSON should preserve annotation ids, labels, selector hints, coordinates, and logic cards for later regeneration.

## QA Checklist

- Default panel is Global PRD.
- Point annotation mode visibly changes cursor/state.
- The prototype scales to fit the left canvas width at desktop viewport sizes without horizontal scrolling.
- Existing prototype buttons/tabs remain clickable because marker layers are pointer-transparent.
- Markers and regions stay aligned when the prototype scrolls vertically.
- Switching prototype tabs/pages filters annotations to the active page/state.
- Previously opened PRDs with old cached annotation data still filter markers by page after reload.
- Global hide/show annotations button hides and restores markers and regions.
- New point markers appear on the prototype and route to a newly created PRD section.
- New region markers create a hidden region outline that appears only after selecting that marker.
- Clear-all removes all markers/regions, clears the marker PRD list, and remains cleared after refresh.
- Clicking a marker scrolls the right PRD document to that marker's section.
- Selected marker and selected PRD section have clear focus styling.
- Copilot rich-text fields grow when multiline content is entered.
- Formatting toolbar buttons apply undo, visible bold, unordered-list, and ordered-list formatting, save the edited content, and do not activate when clicking unrelated card areas.
- Generated PRDs strip `（逻辑卡片版）` / `(逻辑卡片版)` from visible title and exports.
- Header metadata lets the PM name be edited directly and updates modified time automatically after page edits.
- Annotation and logic-card delete buttons require a second confirmation.
- Logic cards can be added, retitled, type-changed, edited, deleted after confirmation, persisted, and exported.
- Field-description cards use Chinese business wording rather than raw implementation field names alone.
- Operations-table prototypes use text operation buttons rather than symbol-only controls, and default filters cover all meaningful displayed table fields with one separate control per field except pure operation columns.
- Page-level tools such as upload/import/download-template sit on the tab row right side; table-data operation buttons such as add/generate/batch-export/refresh sit left-aligned below the filter controls.
- Export includes all edited text, not only initial data.
