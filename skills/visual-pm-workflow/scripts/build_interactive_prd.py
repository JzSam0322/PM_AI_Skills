#!/usr/bin/env python3
"""Build a single-file interactive PRD HTML from a prototype and spec JSON."""
from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import re

DEFAULT_SPEC = {
    "title": "Interactive PRD",
    "global": {
        "background": "Describe the requirement background here.",
        "goals": "Describe business goals and success metrics here.",
        "journey": "Describe the primary user journey here.",
        "mermaid": "flowchart TD\n  A[Open prototype] --> B[Click annotation] --> C[Review PRD]",
    },
    "meta": {
        "exportLogDraft": "",
    },
    "versionLogs": [],
    "changeEvents": [],
    "annotations": [],
}


PAGE_SIGNAL_PATTERNS = (
    r"data-prd-page",
    r"data-page",
    r"data-view",
    r"aria-current",
    r"aria-selected",
    r"role=[\"']tab[\"']",
    r"id=[\"']switcher[\"']",
    r"class=[\"'][^\"']*(?:active|view-switcher|tabs?|segmented)[^\"']*[\"']",
)

OVERLAY_SCOPE_VALUES = {"modal", "dialog", "drawer", "overlay"}


def has_page_signal(prototype: str) -> bool:
    return any(re.search(pattern, prototype, re.IGNORECASE) for pattern in PAGE_SIGNAL_PATTERNS)


def coerce_percent(value: object, default: float, *, minimum: float = 0.0, maximum: float = 100.0) -> float:
    if isinstance(value, str):
        value = value.strip().rstrip("%")
    try:
        number = float(value)
    except (TypeError, ValueError):
        number = default
    if 0 < abs(number) <= 1:
        number *= 100
    number = max(minimum, min(maximum, number))
    return round(number, 2)


def default_point(index: int) -> tuple[float, float]:
    column = index % 4
    row = index // 4
    return 14 + column * 22, min(88, 16 + row * 14)


def normalize_logic_cards(annotation: dict) -> list[dict]:
    cards = annotation.get("logicCards")
    if isinstance(cards, list) and cards:
        normalized = []
        for index, card in enumerate(cards, start=1):
            if not isinstance(card, dict):
                card = {"type": "feature", "title": "Feature", "content": str(card)}
            card_type = card.get("type") or "feature"
            normalized.append(
                {
                    "id": card.get("id") or f"{annotation['id']}-logic-{index}",
                    "type": card_type,
                    "title": card.get("title") or card_type.replace("_", " ").title(),
                    "content": card.get("content") or "",
                }
            )
        return normalized

    legacy = [
        ("feature", "Feature", annotation.get("requirement") or annotation.get("prd")),
        ("fields", "Fields", annotation.get("fields")),
        ("defaults", "Defaults / Empty States", annotation.get("defaults")),
        ("api", "API / Data", annotation.get("api")),
    ]
    return [
        {
            "id": f"{annotation['id']}-logic-{index}",
            "type": card_type,
            "title": title,
            "content": content,
        }
        for index, (card_type, title, content) in enumerate(legacy, start=1)
        if str(content or "").strip()
    ]


def normalize_annotation(annotation: object, index: int, *, prototype_has_page_signal: bool) -> dict:
    if not isinstance(annotation, dict):
        annotation = {"label": f"Annotation {index + 1}", "requirement": str(annotation)}

    fallback_x, fallback_y = default_point(index)
    annotation_id = annotation.get("id") or annotation.get("key") or f"annotation-{index + 1}"
    annotation_type = str(annotation.get("type") or "point").lower()
    if annotation_type not in {"point", "region"}:
        annotation_type = "region" if annotation.get("w") or annotation.get("h") else "point"

    normalized = dict(annotation)
    normalized["id"] = str(annotation_id)
    normalized["label"] = annotation.get("label") or annotation.get("title") or f"Annotation {index + 1}"
    normalized["type"] = annotation_type
    normalized["x"] = coerce_percent(annotation.get("x") or annotation.get("left"), fallback_x, minimum=1, maximum=99)
    normalized["y"] = coerce_percent(annotation.get("y") or annotation.get("top"), fallback_y, minimum=1, maximum=99)
    normalized["selectorHint"] = annotation.get("selectorHint") or annotation.get("selector") or annotation.get("hint") or ""

    if annotation_type == "region":
        normalized["w"] = coerce_percent(annotation.get("w") or annotation.get("width"), 12, minimum=1, maximum=99)
        normalized["h"] = coerce_percent(annotation.get("h") or annotation.get("height"), 8, minimum=1, maximum=99)
        if normalized["x"] + normalized["w"] > 99:
            normalized["w"] = round(99 - normalized["x"], 2)
        if normalized["y"] + normalized["h"] > 99:
            normalized["h"] = round(99 - normalized["y"], 2)

    normalized["pageId"] = annotation.get("pageId") or annotation.get("view") or annotation.get("page") or ""
    normalized["pageLabel"] = annotation.get("pageLabel") or annotation.get("viewLabel") or annotation.get("pageTitle") or ""
    normalized["modalId"] = (
        annotation.get("modalId")
        or annotation.get("dialogId")
        or annotation.get("drawerId")
        or annotation.get("overlayId")
        or ""
    )
    normalized["modalLabel"] = (
        annotation.get("modalLabel")
        or annotation.get("dialogLabel")
        or annotation.get("drawerLabel")
        or annotation.get("overlayLabel")
        or annotation.get("modalTitle")
        or annotation.get("dialogTitle")
        or annotation.get("drawerTitle")
        or ""
    )
    explicit_scope = str(annotation.get("scopeType") or annotation.get("scope") or "").lower()
    normalized["scopeType"] = "modal" if explicit_scope in OVERLAY_SCOPE_VALUES or normalized["modalId"] or normalized["modalLabel"] else "page"
    if normalized["scopeType"] == "modal":
        normalized["pageId"] = normalized["pageId"] or normalized["modalId"]
        normalized["pageLabel"] = normalized["pageLabel"] or normalized["modalLabel"]

    if normalized["scopeType"] != "modal" and (normalized["pageId"] or normalized["pageLabel"]) and not prototype_has_page_signal:
        normalized["allPages"] = True
        normalized["_originalPageScope"] = {
            "pageId": normalized["pageId"],
            "pageLabel": normalized["pageLabel"],
        }

    normalized["logicCards"] = normalize_logic_cards(normalized)
    return normalized


def normalize_spec(spec: dict, prototype: str) -> dict:
    prototype_has_page_signal = has_page_signal(prototype)
    normalized = DEFAULT_SPEC.copy()
    normalized.update(spec or {})
    normalized["global"] = {**DEFAULT_SPEC["global"], **(spec or {}).get("global", {})}
    normalized["meta"] = {**DEFAULT_SPEC["meta"], **(spec or {}).get("meta", {})}
    normalized["versionLogs"] = (spec or {}).get("versionLogs") or []
    normalized["changeEvents"] = (spec or {}).get("changeEvents") or []
    annotations = (spec or {}).get("annotations") or (spec or {}).get("markers") or []
    normalized["annotations"] = [
        normalize_annotation(annotation, index, prototype_has_page_signal=prototype_has_page_signal)
        for index, annotation in enumerate(annotations)
    ]
    normalized.setdefault("_vpm", {})
    normalized["_vpm"]["prototypeHasPageSignal"] = prototype_has_page_signal
    return normalized


def load_spec(path: Path | None) -> dict:
    if not path:
        return DEFAULT_SPEC.copy()
    data = json.loads(path.read_text(encoding="utf-8"))
    merged = DEFAULT_SPEC.copy()
    merged.update(data)
    merged["global"] = {**DEFAULT_SPEC["global"], **data.get("global", {})}
    merged["annotations"] = data.get("annotations", [])
    return merged


def main() -> None:
    parser = argparse.ArgumentParser(description="Build an editable interactive PRD HTML file.")
    parser.add_argument("--prototype", required=True, help="Path to the prototype HTML file to embed.")
    parser.add_argument("--spec", help="Path to the PRD spec JSON file.")
    parser.add_argument("--output", required=True, help="Path for the generated HTML file.")
    parser.add_argument("--title", help="Override the document title.")
    args = parser.parse_args()

    skill_dir = Path(__file__).resolve().parents[1]
    template_path = skill_dir / "assets" / "interactive-prd-template.html"
    template = template_path.read_text(encoding="utf-8")
    prototype = Path(args.prototype).read_text(encoding="utf-8")
    spec = normalize_spec(load_spec(Path(args.spec) if args.spec else None), prototype)
    title = args.title or spec.get("title") or "Interactive PRD"

    def script_json(value: object) -> str:
        """Serialize JSON safely inside an HTML <script> block."""
        return json.dumps(value, ensure_ascii=False).replace("</", "<\\/")

    output = (
        template
        .replace("__DOCUMENT_TITLE_JSON__", script_json(title))
        .replace("__PROTOTYPE_HTML_JSON__", script_json(prototype))
        .replace("__INITIAL_SPEC_JSON__", script_json(spec))
        .replace("__BUILD_TIME_JSON__", script_json(datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    )
    Path(args.output).write_text(output, encoding="utf-8")


if __name__ == "__main__":
    main()
