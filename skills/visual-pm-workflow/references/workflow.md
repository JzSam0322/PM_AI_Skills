# Visual PM Workflow Reference

## Spec JSON Shape

Use this shape with `scripts/build_interactive_prd.py`:

```json
{
  "title": "Project Workflow PRD",
  "global": {
    "background": "Why this product or feature matters, and the current pain point.",
    "goals": "Business goals, success metrics, and scope boundaries.",
    "journey": "The main path from entry point to completed task.",
    "mermaid": "flowchart TD\n  A[Open page] --> B[Review inputs] --> C[Submit changes]"
  },
  "annotations": [
    {
      "id": "submit-changes",
      "label": "Submit",
      "type": "point",
      "x": 73,
      "y": 88,
      "pageLabel": "Settings",
      "selectorHint": "button: Submit",
      "logicCards": [
        {
          "type": "feature",
          "title": "Feature",
          "content": "Describe the business goal, trigger conditions, validation rules, and success or failure feedback after the user submits."
        },
        {
          "type": "fields",
          "title": "Fields",
          "content": "Describe each visible field in business language, including meaning, required rules, enum meanings, and display rules. Avoid raw backend names as the only content."
        },
        {
          "type": "api",
          "title": "API / Data",
          "content": "Describe interface path, method, request fields, response fields, error codes, and refresh strategy when known."
        }
      ]
    }
  ]
}
```

Use `point` annotations for single controls and `region` annotations for panels or grouped areas. `x` and `y` are percentages from the top-left of the full prototype document, not the outer viewer viewport. For `region`, also provide `w` and `h` percentages. Region outlines are hidden by default and are shown only after the user clicks the related numbered marker. Region outlines are pointer-transparent and must not block clicking elements inside the prototype.

For multi-page prototypes, `pageId` and `pageLabel` can scope annotations to a page/state. For overlays, set `scopeType: "modal"` with `modalId` or `modalLabel`; aliases such as `dialogLabel`, `drawerLabel`, `overlayLabel`, `modalTitle`, and `drawerTitle` are accepted. The template detects common active-page signals such as URL `view`, `#switcher button.active`, `.view-switcher button.active`, `[data-view].active`, `[data-page].active`, `[data-prd-page].active`, and `[aria-current="page"]`. It also detects visible overlays such as `dialog[open]`, `[role="dialog"][aria-modal="true"]`, `[aria-modal="true"]`, `.modal.open`, `.modal.active`, `.drawer.open`, `.drawer.active`, `.sheet.open`, and `[data-state="open"]`. When an overlay is open, overlay scope takes priority: matching modal/dialog/drawer annotations and global annotations show, unrelated page annotations hide. If page signals are missing, the generator/template keeps page markers visible instead of allowing the left prototype layer to go blank.

The generator and template normalize imperfect specs automatically: missing coordinates get visible default marker positions, `0-1` ratios and `%` strings are converted to percentages, `left/top/width/height` aliases are accepted, region boxes are clamped inside the prototype, and unsafe page scopes are downgraded to visible markers.

Every annotation should maintain only the logic cards that are needed:

- `feature`: user action, business goal, validation, success/failure state.
- `fields`: business-facing field descriptions in the user's language, required rules, enum meanings, and display rules. Avoid raw-only code/backend names.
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

## Annotation Writing Rules

For every PRD-worthy UI element, write point or region annotations with optional logic cards:

- Feature
- Fields
- Business Rules
- Defaults / Empty States
- API / Data
- Exceptions / Fallbacks

Localize card titles and content to the user's language. Keep labels short because labels appear inside numbered markers and in the PRD document. Put detailed PRD content into logic cards. Prefer precise implementation-facing text over generic descriptions, but keep field cards readable to PMs with business-facing descriptions. Do not force cards that do not apply.

For admin or data-management tables, use the table interaction baseline in both prototypes and annotations: row operation columns use localized text buttons such as View, Edit, Delete, Export, Enable, or Disable instead of symbol-only controls. When filtering is part of the product goal, default filters should map to each meaningful displayed field with a separate control. Do not merge unrelated columns into one vague keyword field unless global search is intentional. Use text inputs for identifiers, names, summaries, contacts, and remarks; use select boxes for category, type, status, role, or permission fields; use start/end date controls for created, updated, uploaded, or last-active time fields. Do not create filters for pure operation columns.

For table pages, separate page-level utilities from table-data operations. Page-level utilities that are not tied to selected rows or table records, such as Import, Upload, Download Template, or Settings, should be visually separate from filters and record operations. Record-level or selected-row operations, such as Add, Batch Export, Refresh, or bulk state changes, should sit near the table or selection context. Keep the filter row focused on field controls plus query and reset actions.

## Interactive HTML Requirements

The final HTML should be understandable to both PMs and reviewers:

- The prototype should scale to fit the available left-side canvas width, not appear in a small fixed preview box and not require horizontal scrolling.
- A global hide/show annotations button should hide and restore all numbered markers and visible region ranges.
- Marker and region overlays must be injected inside the prototype iframe/document so they scroll together with the prototype content.
- When a prototype tab/page changes, page-scoped annotations from the previous page should disappear and matching annotations for the new active page should appear. When a modal/dialog/drawer opens, page annotations should hide and only matching overlay annotations plus global annotations should remain visible.
- If active-page detection fails, or the initial detected page context matches no page-scoped annotation, the marker layer fails open and shows page annotations rather than hiding every marker while the right PRD still contains annotation text. After the user actively switches prototype pages/tabs, use strict page matching again. Do not fail open while an overlay context is detected.
- If localStorage already contains older annotations, the viewer should migrate missing `pageId`, `pageLabel`, and `allPages` from the initial spec by matching annotation ids before rendering markers.
- If localStorage already contains older annotation content, the viewer should migrate legacy `需求 / 字段 / 默认值 / 接口` data into logic cards by matching annotation ids, while preserving user-edited cards.
- Marker overlays must not block normal clicking inside the prototype. Only the small numbered marker itself should capture clicks. Region outlines must never capture clicks.
- Viewers can click numbered markers to route the right PRD document to the corresponding section.
- PMs can switch to point annotation mode and add numbered markers without editing code.
- PMs can drag manually created point markers after creation to refine their coordinates without recreating the annotation.
- PMs can switch to region annotation mode and drag inside the prototype to create a region. The region should stay hidden until its marker is selected.
- PMs can clear all point and region annotations with one confirmed action. Clearing annotations should immediately persist and leave global PRD content intact.
- PMs can edit global PRD text and each marker's needed logic cards directly in the browser. Mermaid remains a source textarea.
- PMs can add, retitle, change type, edit, and delete logic cards per marker. Annotation deletion and logic-card deletion require a second confirmation before content is removed. A marker may omit defaults, API, or exception cards when they are not relevant.
- Visible document titles and exports should avoid internal workflow suffixes, draft labels, or implementation labels unless the user explicitly asks for them.
- The header title and metadata line should expose editable title and product-manager text. Both should display as plain text by default, switch to an input on click, save on blur or Enter, hide the input after blur, and refresh modified time when saved.
- Version-log events should stay concise. Record only annotation add/delete, region add/delete, logic-card add/edit/delete, and global PRD text edits. Do not record marker drag/position adjustments, annotation label edits, annotation scope edits, selector-hint edits, document-title edits, or product-manager metadata edits as version-log events. The read-only HTML export button opens a modal that summarizes those events line by line; submitting the modal appends the text to version history and then exports the read-only file.
- Copilot rich-text fields should auto-grow to fit their content height so long PRD content does not require scrolling inside tiny fields.
- PRD rich-text fields, except Mermaid source, should provide visual formatting controls for undo, bold, unordered lists, and ordered lists. Toolbar actions apply real visible formatting in the page, do not insert Markdown syntax, and trigger localStorage persistence.
- The page should save to localStorage so accidental refreshes do not lose edits.
- Export controls are product features inside the generated PRD shell, not required workflow steps for the generating agent. The shell supports read-only HTML export after users finish revising the PRD in the browser. Markdown and JSON export buttons should not appear in the footer.

## QA Checklist

- Default panel is Global PRD.
- Point annotation mode visibly changes cursor/state.
- The prototype scales to fit the left canvas width at desktop viewport sizes without horizontal scrolling.
- Existing prototype buttons/tabs remain clickable because marker layers are pointer-transparent.
- Markers and regions stay aligned when the prototype scrolls vertically.
- Switching prototype tabs/pages filters annotations to the active page/state; opening modal/dialog/drawer UI filters annotations to the active overlay.
- Single-page prototypes, or prototypes with undetectable active-page state, still show markers even when the spec accidentally contains `pageId` or `pageLabel`.
- Previously opened PRDs with old cached annotation data still filter markers by page after reload.
- Global hide/show annotations button hides and restores markers and regions.
- New point markers appear on the prototype and route to a newly created PRD section.
- Manually created point markers can be dragged to new positions and persist after refresh.
- New region markers create a hidden region outline that appears only after selecting that marker.
- Clear-all removes all markers/regions, clears the marker PRD list, and remains cleared after refresh.
- Clicking a marker scrolls the right PRD document to that marker's section.
- Selected marker and selected PRD section have clear focus styling.
- Copilot rich-text fields grow when multiline content is entered.
- Formatting toolbar buttons apply undo, visible bold, unordered-list, and ordered-list formatting, save the edited content, and do not activate when clicking unrelated card areas.
- Generated PRDs do not add accidental internal workflow labels to visible titles or exports.
- Header title and PM metadata can be edited directly, save on blur or Enter, hide their inputs after blur, and update modified time automatically after page edits.
- Pending change events are summarized in the export modal with one change per line.
- Read-only HTML shows version history from a header `变更记录` button and modal, not as an always-visible body section.
- Annotation and logic-card delete buttons require a second confirmation.
- Logic cards can be added, retitled, type-changed, edited, deleted after confirmation, persisted, and exported.
- Field-description cards use localized business wording rather than raw implementation field names alone.
- Data-table prototypes use text operation buttons rather than symbol-only controls, and filters map clearly to fields users need to query.
- Page-level utilities, selected-row operations, record-level actions, and filters are visually separated.
