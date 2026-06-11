#!/usr/bin/env python3
"""Build a single-file interactive PRD HTML from a prototype and spec JSON."""
from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path

DEFAULT_SPEC = {
    "title": "Interactive PRD",
    "global": {
        "background": "Describe the requirement background here.",
        "goals": "Describe business goals and success metrics here.",
        "journey": "Describe the primary user journey here.",
        "mermaid": "flowchart TD\n  A[Open prototype] --> B[Click annotation] --> C[Review PRD]",
    },
    "annotations": [],
}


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
    spec = load_spec(Path(args.spec) if args.spec else None)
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
