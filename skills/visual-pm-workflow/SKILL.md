---
name: visual-pm-workflow
description: Visual-first product manager workflow for turning rough product ideas, screenshots, Markdown PRDs, or requirements into validated product logic, high-fidelity interactive HTML prototypes, editable PRD annotations, optional function-logic cards, Mermaid flows, and a final single-file HTML PRD viewer/editor. Use when the user asks for PM workflow help, requirement discovery, product analysis, prototype generation, PRD writing, PRD annotations, or an HTML prototype with clickable/editable PRD notes.
---

# Visual PM Workflow

## Core Rule

Run the workflow step by step. Stop after every step marked `PAUSE` and wait for the user before continuing. Do not output later-step deliverables early.

Use the user's language and product context. Keep artifacts concrete: decisions, prototype files, annotation data, Mermaid flow, and final PRD export. Avoid hardcoded local paths, private project names, or business rules from previous tasks.

## Workflow

### Step 1: Capture Requirements And Lock Logic

Clarify these dimensions through one or two conversational rounds before creating UI:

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

### Step 2: Generate HTML Prototype Direction

Create a high-fidelity interactive HTML prototype before Step 3. Use screenshots, sketches, Markdown PRDs, written requirements, or reference products as visual input. Use local project patterns when a codebase exists. For simple standalone prototypes, create a single HTML file that can open directly in a browser.

For admin consoles or data-table prototypes, keep table interactions explicit and reviewable:

- Use text action buttons in the user's language for row operations, not symbol-only controls.
- Give meaningful displayed fields their own filters when filtering is part of the page goal. Use text inputs for free text, selects for enum/status/category fields, and date ranges for time fields.
- Do not merge unrelated fields into one vague keyword box unless the product explicitly needs global search.
- Separate page-level utilities from record-level or selected-row operations. Keep filters focused on field controls and query/reset actions.

`PAUSE`: Wait until the user confirms the prototype direction or generated HTML.

### Step 3: Reverse Parse Prototype Into PRD Annotations

Read the current prototype HTML. Identify PRD-worthy interaction nodes such as buttons, filters, forms, table actions, cards, tabs, drawers, modals, approval actions, and empty/error states.

For each node, create annotation data:

- `id`: stable kebab-case id.
- `label`: short UI-facing label.
- `selectorHint`: element text, role, or CSS hint.
- `logicCards`: optional array of PRD logic cards. Prefer this over fixed `requirement / fields / defaults / api` sections.
  - Use only the cards that matter for the function; do not force a default-value card when the function has no meaningful default state.
  - Recommended card `type` values: `feature`, `fields`, `rules`, `defaults`, `api`, `exceptions`.
  - `fields` card content must use business-facing field descriptions in the user's language, not raw backend/code names alone.
  - Keep card titles human-readable and localized, such as `Feature`, `Fields`, `Business Rules`, `Defaults / Empty States`, `API / Data`, `Exceptions / Fallbacks`.
- `requirement`, `fields`, `defaults`, `api`: legacy fields are still supported for backward compatibility. New specs should either omit them or mirror them into `logicCards`.
- `pageId` or `pageLabel`: optional prototype page/state scope. Use it for multi-tab or multi-state prototypes so annotations only appear on the matching page. Omit both only for annotations that should appear globally, or set `allPages: true`.
- `scopeType: "modal"` with `modalId` or `modalLabel`: optional modal/dialog/drawer scope. Use it for annotations that should appear only while a matching modal, dialog, drawer, sheet, or overlay is open. Common aliases such as `dialogLabel`, `drawerLabel`, `modalTitle`, and `overlayLabel` are supported.
- `x` and `y`: percentage coordinates for a default annotation point when generating the final PRD shell.

The bundled generator and template must normalize imperfect annotation specs automatically: missing coordinates get visible default marker positions, `0-1` ratios and `%` strings are converted to percentages, invalid region sizes are clamped, and page-scoped annotations remain visible when the prototype exposes no reliable active-page signal.

Use point annotations for single controls and region annotations for groups or panels. Region outlines must be hidden by default and appear only after clicking the related numbered marker. Annotation overlays must be embedded inside the prototype iframe so markers and regions move with the prototype when it scrolls.

Draw the business flow with Mermaid, usually `flowchart TD` or `sequenceDiagram`.

`PAUSE`: Show the Mermaid flow and core annotation list. Ask the user to confirm missing branches before generating the interactive PRD HTML.

### Step 4: Generate Editable Interactive PRD

Create a final single-file HTML PRD artifact using `assets/interactive-prd-template.html` or `scripts/build_interactive_prd.py`.

The final HTML must provide:

- Left UI sandbox containing the prototype, with the prototype scaled to fit the available canvas width and avoid horizontal scrolling.
- Global annotation visibility toggle: reviewers can hide/show all markers and region ranges with one button.
- Point annotation mode: the PM can click anywhere on the prototype area to add a numbered marker.
- Manual point markers can be dragged after creation to adjust their coordinates without recreating the annotation.
- Region annotation mode: the PM can drag inside the prototype to create a region annotation. The generated dashed region is hidden by default and displayed only when its numbered marker is selected.
- Viewer mode: clicking a numbered marker routes the right-side PRD document to that marker's section.
- Marker and region layers must be injected inside the prototype iframe, not placed as a separate fixed overlay above it. This keeps markers aligned with the prototype content during internal iframe scrolling.
- Multi-page and overlay filtering: if annotations have `pageId` / `pageLabel`, render only annotations matching the active prototype page/state. If a visible modal/dialog/drawer/sheet/overlay is open, treat it as the current context first and render only annotations whose `scopeType` is `modal` and whose `modalId` / `modalLabel` matches that overlay, plus global annotations.
- Context detection: detect common active page signals such as URL `view`, `#switcher button.active`, `.view-switcher button.active`, `[data-view].active`, `[data-page].active`, or `[aria-current="page"]`; detect common overlay signals such as `dialog[open]`, `[role="dialog"][aria-modal="true"]`, `[aria-modal="true"]`, `.modal.open`, `.modal.active`, `.drawer.open`, `.drawer.active`, and `[data-state="open"]`.
- Page-filter fallback: if the prototype exposes no detectable active-page signal, or the initial detected page context matches no page-scoped annotation, show page annotations instead of silently hiding every marker. After the user actively switches prototype pages/tabs, return to strict page matching. Do not fail open while a modal/dialog/drawer context is detected; modal context must hide unrelated page annotations.
- Marker layers must be pointer-transparent except for the small numbered marker itself. Region outlines must never capture clicks, so users can still click buttons, tabs, table rows, and other elements inside the prototype.
- Right Copilot panel as a continuous global PRD document, not separate region/element cards.
- Editable rich-text fields for global background, goals, and journey; Mermaid remains a source textarea.
- Each marker uses editable, optional function-logic cards instead of a mandatory four-section template. Reviewers can add, edit, delete, and retitle cards per marker.
- Supported card concepts are feature, fields, business rules, defaults / empty states, API / data, and exceptions / fallbacks. Cards are optional and should be omitted when irrelevant.
- Field cards must use business-facing descriptions in the user's language. Avoid leaving implementation-only field lists as the sole content.
- Document titles must stay user-facing. Do not add internal workflow suffixes, draft labels, or implementation labels unless the user explicitly requests them.
- The header title and metadata line must support inline editing: title and product-manager name appear as text by default, switch to inputs on click, save on blur or Enter, hide the input after blur, and update modified time whenever page content is saved.
- Version-log events must stay concise. Record only annotation add/delete, region add/delete, logic-card add/edit/delete, and global PRD text edits. Do not record marker drag/position adjustments, annotation label edits, annotation scope edits, selector-hint edits, document-title edits, or product-manager metadata edits as version-log events. The read-only HTML export button opens a modal that summarizes the pending events line by line; submitting the modal appends the text as a versioned history entry and then exports the read-only file.
- Copilot rich-text fields must grow to fit their content height. Do not force users to scroll inside small text boxes for long PRD content.
- PRD rich-text fields, except Mermaid source, must include visual formatting controls for undo, bold, unordered lists, and ordered lists. Toolbar actions should apply real visual formatting in the page, not insert Markdown syntax, and then trigger localStorage persistence. Mermaid source can rely on native textarea undo.
- Add, edit, save, delete, clear-all, and localStorage persistence for point and region annotations. Delete buttons for annotations and logic cards must show a second confirmation before removing content. Clear-all must require confirmation and then immediately persist the empty annotation list.
- When loading from localStorage, migrate saved annotations by matching ids against the initial spec and restoring official marker coordinates, region ranges, missing `pageId`, `pageLabel`, and `allPages`. Migrate legacy four-section fields into logic cards when needed.
- Export controls are product features inside the generated PRD shell, not separate workflow steps. The template includes read-only HTML export for users after they finish revising the PRD; Markdown and JSON export buttons should not appear in the footer.
- Clear selected-marker and selected-PRD-section focus styling.

Use the bundled script for deterministic generation. Resolve `SKILL_DIR` to the directory that contains this `SKILL.md`; do not hardcode a user-specific absolute path:

```bash
SKILL_DIR="/path/to/visual-pm-workflow"
python3 "$SKILL_DIR/scripts/build_interactive_prd.py" \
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
- Initial load shows existing annotations even when the prototype's default active-page signal does not match generated page labels yet; switching prototype tabs/pages then hides annotations from the previous page and shows only matching current-page annotations. Opening a modal/dialog/drawer hides page annotations and shows only matching overlay annotations plus global annotations.
- Reloading a previously opened PRD still respects page-scoped annotations, even if older localStorage data did not include `pageLabel`.
- The global hide/show annotations button hides and restores both markers and visible region ranges.
- The default right panel shows the global PRD document.
- Copilot rich-text fields grow with content and formatting controls apply undo, visible bold, unordered lists, and ordered lists without inserting Markdown syntax into the editor.
- User-facing titles and exports do not contain internal workflow labels or accidental draft suffixes.
- The title and PM metadata can be edited directly, save on blur or Enter, hide their inputs after blur, and automatically refresh modified time after edits.
- Manual point markers can be dragged to new positions and persist after refresh.
- The export modal summarizes meaningful pending change events with one change per line before generating read-only HTML. Dragging markers to refine position should persist but should not appear in the version log.
- Read-only HTML exposes version history from a header `变更记录` button and modal, not as an always-visible body section.
- Annotation deletion and logic-card deletion both require a second confirmation.
- Logic cards can be added, edited, retitled, deleted after confirmation, and exported. A marker with no default-value needs should not be forced to show a default-value card.
- Field cards use localized business explanations rather than raw technical field names alone.
- Data-table prototypes use text operation buttons rather than symbol-only controls, and filters map clearly to the fields users need to query.
- Page-level utilities, selected-row operations, record-level actions, and filters are visually separated.
- Point annotation mode adds new numbered markers on the prototype.
- Region annotation mode creates a hidden dashed region plus a numbered marker; clicking that marker reveals the region range.
- Clear-all removes every marker and region, clears the right-side marker document, and persists after refresh.
- Clicking a marker scrolls/routes the right PRD document to the matching marker section.
- Edited content persists after refresh through localStorage.
- Mermaid renders or falls back to editable source text.

End with concise usage guidance: add point or region markers, drag manual point markers to refine placement, maintain the global PRD text and each marker's needed logic cards, click markers to show any associated region and route to the relevant document position. Mention that read-only HTML export opens a change-log modal inside the generated PRD shell after users finish revisions.

## Resources

- `references/workflow.md`: Detailed schema, prompts, annotation writing rules, and QA checklist. Read when creating specs or validating outputs.
- `assets/interactive-prd-template.html`: Single-file editable PRD shell with width-fitted prototype, iframe-embedded point/region markers, PRD document routing, auto-growing rich-text PRD editors, persistence, and export.
- `scripts/build_interactive_prd.py`: Deterministically combines a prototype HTML file and spec JSON into the final interactive PRD HTML.
