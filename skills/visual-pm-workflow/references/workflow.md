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
      "requirement": "说明用户点击保存后的业务目标、触发条件、校验规则、成功/失败反馈。",
      "fields": "列出保存接口涉及字段，如 configVersion、welcomeText、questionIds。",
      "defaults": "说明默认值、空状态和未配置时的系统行为。",
      "api": "说明接口路径、方法、入参、出参、错误码和刷新策略。"
    }
  ]
}
```

Use `point` annotations for single controls and `region` annotations for panels or grouped areas. `x` and `y` are percentages from the top-left of the full prototype document, not the outer viewer viewport. For `region`, also provide `w` and `h` percentages. Region outlines are hidden by default and are shown only after the user clicks the related numbered marker. Region outlines are pointer-transparent and must not block clicking elements inside the prototype.

For multi-page prototypes, add `pageId` or `pageLabel` to every page-specific annotation. Leave both empty only for global annotations, or set `allPages: true`. The template detects common active-page signals such as URL `view`, `#switcher button.active`, `.view-switcher button.active`, `[data-view].active`, `[data-page].active`, and `[aria-current="page"]`.

Every annotation should maintain four editable PRD sections:

- `requirement`: user action, business rule, validation, success/failure state.
- `fields`: fields, types, required flags, enum values, display rules.
- `defaults`: default values, empty/loading/disabled states, initialization rules.
- `api`: frontend/backend interface, method, parameters, response, error codes, refresh strategy.

For backward compatibility, a legacy `prd` string is allowed and will be imported into `requirement`, but new specs should use the four explicit fields above.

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

For every PRD-worthy UI element, write point annotations with these four headings:

- 需求
- 字段
- 默认值
- 接口

Keep labels short because labels appear inside numbered markers and in the PRD document. Put detailed PRD content into the four annotation fields. Prefer precise implementation-facing text over generic descriptions.

## Interactive HTML Requirements

The final HTML should be understandable to both PMs and reviewers:

- The prototype should scale to fit the available left-side canvas width, not appear in a small fixed preview box and not require horizontal scrolling.
- A global hide/show annotations button should hide and restore all numbered markers and visible region ranges.
- Marker and region overlays must be injected inside the prototype iframe/document so they scroll together with the prototype content.
- When a prototype tab/page changes, page-scoped annotations from the previous page should disappear and matching annotations for the new active page should appear.
- If localStorage already contains older annotations, the viewer should migrate missing `pageId`, `pageLabel`, and `allPages` from the initial spec by matching annotation ids before rendering markers.
- If localStorage already contains older annotation content, the viewer should fill blank `需求 / 字段 / 默认值 / 接口` sections from the initial spec by matching annotation ids, while preserving fields users have edited.
- Marker overlays must not block normal clicking inside the prototype. Only the small numbered marker itself should capture clicks. Region outlines must never capture clicks.
- Viewers can click numbered markers to route the right PRD document to the corresponding section.
- PMs can switch to point annotation mode and add numbered markers without editing code.
- PMs can switch to region annotation mode and drag inside the prototype to create a region. The region should stay hidden until its marker is selected.
- PMs can clear all point and region annotations with one confirmed action. Clearing annotations should immediately persist and leave global PRD content intact.
- PMs can edit global PRD text and each marker's `需求 / 字段 / 默认值 / 接口` rich-text fields directly in the browser. Mermaid remains a source textarea.
- Copilot rich-text fields should auto-grow to fit their content height so long PRD content does not require scrolling inside tiny fields.
- PRD rich-text fields, except Mermaid source, should provide visual formatting controls for bold, unordered lists, and ordered lists. Toolbar actions apply real visible formatting in the page, do not insert Markdown syntax, and trigger localStorage persistence.
- The page should save to localStorage so accidental refreshes do not lose edits.
- Export Markdown should be readable as a standalone PRD.
- Export JSON should preserve annotation ids, labels, selector hints, coordinates, and the four PRD fields for later regeneration.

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
- Formatting toolbar buttons apply visible bold, unordered-list, and ordered-list formatting, save the edited content, and do not activate when clicking unrelated card areas.
- Export includes all edited text, not only initial data.
