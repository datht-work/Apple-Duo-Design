#!/usr/bin/env python3
"""
Export iPhone Duo User Stories directly from references/user-stories-catalog.md
into Jira CSV, Linear CSV, or JSON tickets filtered by app type and MoSCoW priority.

Usage:
    python3 scripts/export_backlog.py --app-type ecommerce --format jira --output duo-jira.csv
    python3 scripts/export_backlog.py --app-type messaging --format linear --output duo-linear.csv
    python3 scripts/export_backlog.py --app-type all --format json
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = REPO_ROOT / "references" / "user-stories-catalog.md"

APP_TYPE_ALIASES: Dict[str, str] = {
    "social": "Social/Messaging",
    "messaging": "Social/Messaging",
    "chat": "Social/Messaging",
    "productivity": "Productivity",
    "ecommerce": "E-Commerce",
    "shopping": "E-Commerce",
    "media": "Media/Entertainment",
    "video": "Media/Entertainment",
    "games": "Games",
    "camera": "Camera/Photo",
    "photo": "Camera/Photo",
    "maps": "Maps/Navigation",
    "navigation": "Maps/Navigation",
    "reading": "Reading/News",
    "news": "Reading/News",
}

PHASE_BY_MOSCOW: Dict[str, str] = {
    "Must": "Phase A: Launch-Ready",
    "Should": "Phase B: Fast-Follow",
    "Could": "Phase C: Delight",
    "Won't": "Out of Scope",
}

JIRA_PRIORITY: Dict[str, str] = {
    "Must": "Highest",
    "Should": "High",
    "Could": "Medium",
    "Won't": "Low",
}

LINEAR_PRIORITY: Dict[str, int] = {
    "Must": 1,     # Urgent
    "Should": 2,   # High
    "Could": 3,    # Medium
    "Won't": 4,    # Low
}


@dataclass
class UserStory:
    story_id: str
    numeric_id: str
    category: str
    title: str
    moscow: str
    phase: str
    narrative: str
    acceptance_criteria: List[str]


def parse_catalog(path: Path) -> Tuple[List[UserStory], Dict[str, Dict[str, List[str]]]]:
    text = path.read_text(encoding="utf-8")
    stories: List[UserStory] = []
    current_category = "General"

    category_pattern = re.compile(r"^## Category \d+:\s*(.+)$", re.MULTILINE)
    story_pattern = re.compile(r"^### (US-(\d+\.\d+)):\s*(.+)$", re.MULTILINE)

    # Split text into story blocks while tracking category headings
    headings: List[Tuple[int, str, re.Match[str]]] = []
    for m in category_pattern.finditer(text):
        headings.append((m.start(), "cat", m))
    for m in story_pattern.finditer(text):
        headings.append((m.start(), "story", m))
    matrix_match = re.search(r"^## Quick Reference: Story Selection by App Type", text, re.MULTILINE)
    matrix_start = matrix_match.start() if matrix_match else len(text)
    headings.sort(key=lambda item: item[0])

    for i, (pos, kind, match) in enumerate(headings):
        if kind == "cat":
            current_category = match.group(1).strip()
            continue

        next_pos = headings[i + 1][0] if i + 1 < len(headings) else matrix_start
        block = text[match.end():min(next_pos, matrix_start)].strip()

        story_id = match.group(1)
        numeric_id = match.group(2)
        title = match.group(3).strip()

        prio_match = re.search(r"\*\*Priority\*\*:\s*(Must|Should|Could|Won't)", block)
        moscow = prio_match.group(1) if prio_match else "Should"

        # Extract narrative lines before **Priority**
        narrative_end = prio_match.start() if prio_match else len(block)
        narrative = " ".join(
            line.strip() for line in block[:narrative_end].splitlines() if line.strip()
        )

        criteria = [
            m_ac.group(1).strip()
            for m_ac in re.finditer(r"^- \[ \]\s*(.+)$", block, re.MULTILINE)
        ]

        stories.append(
            UserStory(
                story_id=story_id,
                numeric_id=numeric_id,
                category=current_category,
                title=title,
                moscow=moscow,
                phase=PHASE_BY_MOSCOW.get(moscow, "Phase B: Fast-Follow"),
                narrative=narrative,
                acceptance_criteria=criteria,
            )
        )

    # Parse app-type selection matrix
    app_matrix: Dict[str, Dict[str, List[str]]] = {}
    if matrix_match:
        matrix_text = text[matrix_start:]
        row_re = re.compile(r"^\|\s*\*\*(.+?)\*\*\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|", re.MULTILINE)
        for rm in row_re.finditer(matrix_text):
            app_name = rm.group(1).strip()
            parse_ids = lambda s: [tok.strip() for tok in s.split(",") if re.match(r"^\d+\.\d+$", tok.strip())]
            app_matrix[app_name] = {
                "Must": parse_ids(rm.group(2)),
                "Should": parse_ids(rm.group(3)),
                "Could": parse_ids(rm.group(4)),
            }

    return stories, app_matrix


def filter_stories(
    stories: List[UserStory],
    app_matrix: Dict[str, Dict[str, List[str]]],
    app_type: str,
    moscow_filter: Optional[str],
) -> List[UserStory]:
    selected: List[UserStory] = []
    if app_type == "all":
        selected = list(stories)
    else:
        canonical = APP_TYPE_ALIASES.get(app_type.lower())
        if not canonical or canonical not in app_matrix:
            raise ValueError(
                f"Unknown app-type '{app_type}'. Valid choices: all, {', '.join(sorted(APP_TYPE_ALIASES))}"
            )
        by_num = {s.numeric_id: s for s in stories}
        for prio in ("Must", "Should", "Could"):
            for num_id in app_matrix[canonical][prio]:
                if num_id in by_num:
                    base = by_num[num_id]
                    selected.append(
                        UserStory(
                            story_id=base.story_id,
                            numeric_id=base.numeric_id,
                            category=base.category,
                            title=base.title,
                            moscow=prio,
                            phase=PHASE_BY_MOSCOW[prio],
                            narrative=base.narrative,
                            acceptance_criteria=base.acceptance_criteria,
                        )
                    )

    if moscow_filter:
        selected = [s for s in selected if s.moscow.lower() == moscow_filter.lower()]
    return selected


def format_description(story: UserStory) -> str:
    ac_lines = "\n".join(f"- [ ] {ac}" for ac in story.acceptance_criteria)
    return f"{story.narrative}\n\nAcceptance Criteria:\n{ac_lines}"


def render_jira_csv(stories: List[UserStory], app_type: str) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Summary", "Issue Type", "Priority", "Labels", "Epic Name", "Description"])
    for s in stories:
        labels = f"iphone-duo,{app_type.lower()},{s.moscow.lower()}"
        writer.writerow([
            f"[{s.story_id}] {s.title}",
            "Story",
            JIRA_PRIORITY.get(s.moscow, "Medium"),
            labels,
            s.phase,
            format_description(s),
        ])
    return buf.getvalue()


def render_linear_csv(stories: List[UserStory], app_type: str) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Title", "Description", "Priority", "Labels", "State"])
    for s in stories:
        labels = f"iphone-duo, {app_type.lower()}, {s.phase}"
        writer.writerow([
            f"[{s.story_id}] {s.title}",
            format_description(s),
            LINEAR_PRIORITY.get(s.moscow, 3),
            labels,
            "Backlog",
        ])
    return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export iPhone Duo User Stories to Jira CSV, Linear CSV, or JSON."
    )
    parser.add_argument(
        "--app-type",
        default="all",
        help="App category filter (all, ecommerce, messaging, social, productivity, media, games, camera, maps, reading)",
    )
    parser.add_argument(
        "--moscow",
        choices=("Must", "Should", "Could"),
        help="Optional MoSCoW priority filter",
    )
    parser.add_argument(
        "--format",
        choices=("jira", "linear", "json"),
        default="jira",
        help="Export format (default: jira)",
    )
    parser.add_argument("--output", type=Path, help="Optional output file path")
    args = parser.parse_args()

    stories, matrix = parse_catalog(CATALOG_PATH)
    try:
        filtered = filter_stories(stories, matrix, args.app_type, args.moscow)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.format == "json":
        rendered = json.dumps(
            {"app_type": args.app_type, "count": len(filtered), "stories": [asdict(s) for s in filtered]},
            indent=2,
        ) + "\n"
    elif args.format == "linear":
        rendered = render_linear_csv(filtered, args.app_type)
    else:
        rendered = render_jira_csv(filtered, args.app_type)

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Exported {len(filtered)} stories ({args.format}) to {args.output}")
    else:
        print(rendered, end="")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
