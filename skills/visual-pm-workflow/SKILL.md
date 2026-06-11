---
name: visual-pm-workflow
description: Visual-first product manager workflow for turning rough product ideas, screenshots, Markdown PRDs, or requirements into validated business logic, high-fidelity interactive HTML prototypes, editable PRD annotations with optional function-logic cards, Mermaid flows, and a final single-file HTML PRD viewer/editor. Use when the user asks for PM workflow help, requirement discovery, product analysis, prototype generation, PRD writing, PRD annotations, Figma-to-HTML planning, or an HTML prototype with clickable/editable PRD copilot notes.
---

# Visual PM Workflow

## Core Rule

Run the workflow step by step. Stop after every step marked `PAUSE` and wait for the user before continuing. Do not output later-step deliverables early.

Prefer Chinese output when the user works in Chinese. Keep the working artifacts concrete: decisions, prototype files, annotation data, Mermaid flow, and final PRD export.

## Workflow

### Step 1: Capture Requirements And Lock Logic

Clarify these dimensions through 1-2 conversational rounds before creating UI:

- Business goal and core scenario: who has what problem, and why this product matters.
- Core user journey: entry point, main steps, success state, fallback states.
- Hidden business rules: permissions, approval flows, data isolation, calculations, quotas, risk controls, backend validations.
- Visual and interaction preference: reference products, screenshots, desired density, tone, platform, and interaction style.

Then output a `Logic Snapshot` with:

- Goal
- Primary users
- Main journey
- Key business rules
- Data objects
- Edge cases and open questions
- Visual direction

`PAUSE`: Ask the user to confirm the underlying logic before moving to Step 2.

### Step 2: Generate Visual Direction

Offer two paths:

- Path A, Figma custom: provide a precise Figma AI prompt with `Design System & Style`, `Layout Structure`, `Core Components`, and `User Flow in View`.
- Path B, screenshot-to-HTML: ask for a screenshot, sketch, or reference style and generate the prototype HTML directly.

For Path B, create a high-fidelity interactive HTML prototype before Step 3. Use local project patterns when a codebase exists. For simple standalone prototypes, create a single HTML file that can open directly in a browser.

For management console or operations-table prototypes, follow the table interaction baseline: operation columns must use clear text buttons such as `查看详情`, `编辑`, `删除`, `导出`, `启用`, or `停用`, not symbol-only or icon-only controls. Default filter areas should cover every meaningful displayed table field with a separate control per field. Do not merge multiple columns into one shared keyword box such as `编号 / 问题 / 回答内容`. Use individual input boxes for text fields, select boxes for status/category/type fields, and start/end date controls for time fields. Omit only pure operation columns from filtering.

For table pages, separate page-level tools from table-data operations. Page-level tools that are not tied to selected rows or table records, such as `上传`, `导入`, and `下载模板`, should sit in the same row as the page's segmented/tab control and align to the right. Table-data operations such as `新增`, `AI生成`, `批量导出`, and `刷新` should sit on a separate row directly below the filter controls and align to the left. Keep the filter row dedicated to field controls plus `查询` and `重置`.

`PAUSE`: Wait until the user chooses a path and confirms the prototype direction or generated HTML.

### Step 3: Reverse Parse Prototype Into PRD Annotations

Read the current prototype HTML. Identify PRD-worthy interaction nodes such as buttons, filters, forms, table actions, cards, tabs, drawers, modals, approval actions, and empty/error states.

For each node, create annotation data:

- `id`: stable kebab-case id.
- `label`: short UI-facing label.
- `selectorHint`: element text, role, or CSS hint.
- `logicCards`: optional array of PRD logic cards. Prefer this over fixed `requirement / fields / defaults / api` sections.
  - Use only the cards that matter for the function; do not force a default-value card when the function has no meaningful default state.
  - Recommended card `type` values: `feature`, `fields`, `rules`, `defaults`, `api`, `exceptions`.
  - `fields` card content must use Chinese business field descriptions, not raw backend/code names. For example, write “店铺标识：当前供应商店铺唯一 ID；机器人昵称：买家侧展示的客服名称”， not only `supplierId, robotName`.
  - Keep card titles human-readable, such as `功能说明`, `字段说明`, `业务规则`, `默认/空状态`, `接口/数据`, `异常与兜底`.
- `requirement`, `fields`, `defaults`, `api`: legacy fields are still supported for backward compatibility. New specs should either omit them or mirror them into `logicCards`.
- `pageId` or `pageLabel`: optional prototype page/state scope. Use it for multi-tab or multi-state prototypes so annotations only appear on the matching page. Omit both only for annotations that should appear globally, or set `allPages: true`.
- `x` and `y`: percentage coordinates for a default annotation point when generating the final PRD shell.

Use point annotations for single controls and region annotations for groups or panels. Region outlines must be hidden by default and appear only after clicking the related numbered marker. Annotation overlays must be embedded inside the prototype iframe so markers and regions move with the prototype when it scrolls.

Draw the business flow with Mermaid, usually `flowchart TD` or `sequenceDiagram`.

`PAUSE`: Show the Mermaid flow and core annotation list. Ask the user to confirm missing branches before generating the interactive PRD HTML.

### Step 4: Generate Editable Interactive PRD

Create a final single-file HTML PRD artifact using `assets/interactive-prd-template.html` or `scripts/build_interactive_prd.py`.

The final HTML must provide:

- Left UI sandbox containing the prototype, with the prototype scaled to fit the available canvas width and avoid horizontal scrolling.
- Global annotation visibility toggle: reviewers can hide/show all markers and region ranges with one button.
- Point annotation mode: the PM can click anywhere on the prototype area to add a numbered marker.
- Region annotation mode: the PM can drag inside the prototype to create a region annotation. The generated dashed region is hidden by default and displayed only when its numbered marker is selected.
- Viewer mode: clicking a numbered marker routes the right-side PRD document to that marker's section.
- Marker and region layers must be injected inside the prototype iframe, not placed as a separate fixed overlay above it. This keeps markers aligned with the prototype content during internal iframe scrolling.
- Multi-page filtering: if annotations have `pageId` or `pageLabel`, render only the annotations that match the active prototype page/state. Detect common active state signals such as URL `view`, `#switcher button.active`, `.view-switcher button.active`, `[data-view].active`, `[data-page].active`, or `[aria-current="page"]`.
- Marker layers must be pointer-transparent except for the small numbered marker itself. Region outlines must never capture clicks, so users can still click buttons, tabs, table rows, and other elements inside the prototype.
- Right Copilot panel as a continuous global PRD document, not separate region/element cards.
- Editable rich-text fields for global background, goals, and journey; Mermaid remains a source textarea.
- Each marker uses editable, optional 功能逻辑卡片 instead of a mandatory four-section template. Reviewers can add, edit, delete, and retitle cards per marker.
- Supported card types are 功能说明、字段说明、业务规则、默认/空状态、接口/数据、异常与兜底. Cards are optional and should be omitted when irrelevant.
- 字段说明 cards must use Chinese business-facing descriptions. Avoid leaving implementation-only field lists as the sole content.
- The header metadata line under the title must show editable product-manager information and automatic modified time: product-manager name can be maintained directly in the page, and modified time updates whenever page content is saved.
- Copilot rich-text fields must grow to fit their content height. Do not force users to scroll inside small text boxes for long PRD content.
- PRD rich-text fields, except Mermaid source, must include visual formatting controls for undo, bold, unordered lists, and ordered lists. Toolbar actions should apply real visual formatting in the page, not insert Markdown syntax, and then trigger localStorage persistence. Mermaid source can rely on native textarea undo.
- Add, edit, save, delete, clear-all, and localStorage persistence for point and region annotations. Delete buttons for annotations and logic cards must show a second confirmation before removing content. Clear-all must require confirmation and then immediately persist the empty annotation list.
- When loading from localStorage, migrate saved annotations by matching ids against the initial spec and restoring official marker coordinates, region ranges, missing `pageId`, `pageLabel`, and `allPages`. Migrate legacy four-section fields into logic cards when needed.
- Export buttons for Markdown and JSON.
- Clear selected-marker and selected-PRD-section focus styling.

Use the bundled script for deterministic generation:

```bash
python3 /visual-pm-workflow/scripts/build_interactive_prd.py \
  --prototype path/to/prototype.html \
  --spec path/to/spec.json \
  --output path/to/interactive-prd.html
```

If no JSON spec exists, create one matching `references/workflow.md` before running the script.

### Step 5: Verify And Deliver

Open or serve the resulting HTML when feasible. Verify:

- The prototype scales to fit the available left canvas width without horizontal scrolling at desktop viewport sizes.
- Existing prototype controls remain clickable when not in annotation mode.
- Markers and region outlines move with the prototype content when the iframe scrolls vertically.
- Switching prototype tabs/pages hides annotations from the previous page and shows only matching current-page annotations.
- Reloading a previously opened PRD still respects page-scoped annotations, even if older localStorage data did not include `pageLabel`.
- The global hide/show annotations button hides and restores both markers and visible region ranges.
- The default right panel shows the global PRD document.
- Copilot rich-text fields grow with content and formatting controls apply undo, visible bold, unordered lists, and ordered lists without inserting Markdown syntax into the editor.
- The title metadata line lets the PM name be edited directly and automatically refreshes modified time after edits.
- Annotation deletion and logic-card deletion both require a second confirmation.
- Logic cards can be added, edited, retitled, deleted after confirmation, and exported. A marker with no default-value needs should not be forced to show a default-value card.
- Field cards use Chinese business field explanations rather than raw technical field names.
- Operations-table prototypes use text operation buttons rather than symbol-only controls, and their default filters cover all meaningful displayed table fields with one separate control per field except pure operation columns.
- Page-level tools such as upload/import/download-template sit on the tab row right side; table-data operation buttons such as add/generate/batch-export/refresh sit left-aligned below the filter controls.
- Point annotation mode adds new numbered markers on the prototype.
- Region annotation mode creates a hidden dashed region plus a numbered marker; clicking that marker reveals the region range.
- Clear-all removes every marker and region, clears the right-side marker document, and persists after refresh.
- Clicking a marker scrolls/routes the right PRD document to the matching marker section.
- Edited content persists after refresh through localStorage.
- Export Markdown and JSON include global PRD plus all annotations.
- Mermaid renders or falls back to editable source text.

End with concise usage guidance: add point or region markers, maintain the global PRD text and each marker's needed logic cards, click markers to show any associated region and route to the relevant document position, and export the final document.

## Resources

- `references/workflow.md`: Detailed schema, prompts, annotation writing rules, and QA checklist. Read when creating specs or validating outputs.
- `assets/interactive-prd-template.html`: Single-file editable PRD shell with width-fitted prototype, iframe-embedded point/region markers, PRD document routing, auto-growing rich-text PRD editors, persistence, and export.
- `scripts/build_interactive_prd.py`: Deterministically combines a prototype HTML file and spec JSON into the final interactive PRD HTML.
