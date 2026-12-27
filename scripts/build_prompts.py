#!/usr/bin/env python3
"""
Build and verify synced prompt packs for the Apple-Duo-Design repository.

Usage:
    python3 scripts/build_prompts.py              # Regenerate mega prompt + role packs
    python3 scripts/build_prompts.py --check      # Verify all generated packs are up-to-date
    python3 scripts/build_prompts.py --check-links # Verify relative Markdown links across docs
    python3 scripts/build_prompts.py --check-all  # Run both --check and --check-links (CI)
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_FILE = REPO_ROOT / "SKILL.md"
REFS_DIR = REPO_ROOT / "references"
PROMPTS_DIR = REPO_ROOT / "prompts"

GENERATED_BANNER = (
    "<!-- AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.\n"
    "     Source of truth: SKILL.md and references/*.md\n"
    "     Regenerate with: python3 scripts/build_prompts.py -->\n\n"
)

# Ordered manifest for each generated prompt bundle.
# Tuple format: (output_relative_path, role_preamble_or_None, list_of_reference_filenames)
PACK_MANIFEST: List[Tuple[str, str | None, List[str]]] = [
    (
        "apple_duo_mega_prompt.md",
        None,
        [
            "hig-summary.md",
            "screen-spec-template.md",
            "design-system-guide.md",
            "vertical-rail-design-guide.md",
            "figma-handoff-guide.md",
            "pm-checklist.md",
            "prd-template.md",
            "analytics-tracking-plan.md",
            "user-stories-catalog.md",
            "competitive-analysis.md",
            "app-category-guide.md",
            "visual-patterns.md",
            "audit-report-template.md",
            "engineering-handoff.md",
            "code-audit-guide.md",
            "qa-testing-guide.md",
        ],
    ),
    (
        "prompts/triad-kickoff-pack.md",
        "> **Active Role Pack: Triad Mode (Prod × Design × Dev × QA)**\n"
        "> Use this lean bundle to align on a single screen or feature and produce a "
        "Unified Screen Transformation Spec.\n",
        [
            "screen-spec-template.md",
            "hig-summary.md",
            "design-system-guide.md",
            "vertical-rail-design-guide.md",
            "visual-patterns.md",
            "app-category-guide.md",
        ],
    ),
    (
        "prompts/pm-pack.md",
        "> **Active Role Pack: Product Manager (PM Mode)**\n"
        "> Default to Track 2 (Phase 0–4: Audit → PRD → Telemetry → User Stories → Phasing Roadmap).\n",
        [
            "hig-summary.md",
            "app-category-guide.md",
            "pm-checklist.md",
            "audit-report-template.md",
            "prd-template.md",
            "analytics-tracking-plan.md",
            "user-stories-catalog.md",
            "competitive-analysis.md",
            "visual-patterns.md",
            "screen-spec-template.md",
        ],
    ),
    (
        "prompts/design-pack.md",
        "> **Active Role Pack: UX/UI Designer (Design Mode)**\n"
        "> Default to Track 3 (Outer-first audit, Adaptive Tokens, 5-Pose layouts, "
        "Vertical Side Rail & iconography, Split/Arrangement views, and Figma handoff).\n",
        [
            "hig-summary.md",
            "design-system-guide.md",
            "vertical-rail-design-guide.md",
            "figma-handoff-guide.md",
            "visual-patterns.md",
            "app-category-guide.md",
            "screen-spec-template.md",
            "competitive-analysis.md",
        ],
    ),
    (
        "prompts/dev-pack.md",
        "> **Active Role Pack: Engineering (Dev Mode — Active Coding)**\n"
        "> Default to Track 4 (Codebase/PR audit, Native SwiftUI & UIKit implementation "
        "primary + Hybrid/Cross-Platform support, State Persistence & Telemetry contracts).\n",
        [
            "hig-summary.md",
            "engineering-handoff.md",
            "code-audit-guide.md",
            "design-system-guide.md",
            "analytics-tracking-plan.md",
            "screen-spec-template.md",
            "visual-patterns.md",
            "qa-testing-guide.md",
        ],
    ),
    (
        "prompts/qa-pack.md",
        "> **Active Role Pack: Quality Assurance (QA Mode)**\n"
        "> Default to Track 4 QA verification (5-Pose Test Matrix, Outer ↔ Inner "
        "transition stress tests, Accessibility, Edge Cases, and Severity Triage).\n",
        [
            "hig-summary.md",
            "qa-testing-guide.md",
            "audit-report-template.md",
            "screen-spec-template.md",
            "user-stories-catalog.md",
        ],
    ),
]


def read_text_normalized(path: Path) -> str:
    """Read UTF-8 text and normalize line endings to LF with trailing newline stripped."""
    return path.read_text(encoding="utf-8").replace("\r\n", "\n").strip()


def render_pack(preamble: str | None, ref_files: List[str]) -> str:
    """Assemble SKILL.md and selected reference docs into a single Markdown bundle."""
    sections: List[str] = [read_text_normalized(SKILL_FILE)]
    if preamble:
        sections.append(preamble.strip())

    for ref_name in ref_files:
        ref_path = REFS_DIR / ref_name
        if not ref_path.is_file():
            raise FileNotFoundError(f"Missing reference file: {ref_path}")
        sections.append(read_text_normalized(ref_path))

    body = "\n\n---\n\n".join(sections)
    return GENERATED_BANNER + body + "\n"


def check_all_refs_covered() -> List[str]:
    """Ensure every markdown file in references/ is included in apple_duo_mega_prompt.md."""
    mega_refs = set(PACK_MANIFEST[0][2])
    actual_refs = {p.name for p in REFS_DIR.glob("*.md")}
    missing = sorted(actual_refs - mega_refs)
    return missing


def build_or_check(check_only: bool) -> int:
    missing_from_manifest = check_all_refs_covered()
    if missing_from_manifest:
        print(
            "ERROR: These files in references/ are not listed in PACK_MANIFEST "
            "(apple_duo_mega_prompt.md):",
            ", ".join(missing_from_manifest),
            file=sys.stderr,
        )
        return 1

    out_of_sync: List[str] = []
    for rel_out, preamble, ref_files in PACK_MANIFEST:
        out_path = REPO_ROOT / rel_out
        expected = render_pack(preamble, ref_files)

        if check_only:
            if not out_path.is_file():
                out_of_sync.append(f"{rel_out} (missing)")
            else:
                current = out_path.read_text(encoding="utf-8").replace("\r\n", "\n")
                if current != expected:
                    out_of_sync.append(f"{rel_out} (out of sync)")
        else:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(expected, encoding="utf-8")
            size_kb = len(expected.encode("utf-8")) / 1024
            print(f"Built {rel_out} ({size_kb:.1f} KB, {len(ref_files)} refs)")

    if check_only:
        if out_of_sync:
            print("ERROR: Generated prompt packs are out of sync:", file=sys.stderr)
            for item in out_of_sync:
                print(f"  - {item}", file=sys.stderr)
            print("Run: python3 scripts/build_prompts.py", file=sys.stderr)
            return 1
        print(f"OK: All {len(PACK_MANIFEST)} generated prompt packs are in sync.")
    return 0


LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def check_markdown_links() -> int:
    """Validate relative file links in source Markdown files."""
    files_to_check: List[Path] = [
        REPO_ROOT / "README.md",
        SKILL_FILE,
        *sorted(REFS_DIR.glob("*.md")),
    ]
    quick_prompts = PROMPTS_DIR / "quick-prompts.md"
    if quick_prompts.is_file():
        files_to_check.append(quick_prompts)
    examples_dir = REPO_ROOT / "examples"
    if examples_dir.is_dir():
        files_to_check.extend(sorted(examples_dir.glob("*.md")))

    broken: Dict[str, List[str]] = {}
    for md_file in files_to_check:
        text = md_file.read_text(encoding="utf-8")
        # Strip fenced code blocks so template placeholders aren't treated as real links
        cleaned = re.sub(r"```[\s\S]*?```", "", text)
        for match in LINK_RE.finditer(cleaned):
            raw_target = match.group(1).strip()
            if (
                not raw_target
                or raw_target.startswith(("http://", "https://", "mailto:", "#"))
                or raw_target.startswith("[")
            ):
                continue
            target_path_str = raw_target.split("#", 1)[0]
            if not target_path_str:
                continue
            resolved = (md_file.parent / target_path_str).resolve()
            if not resolved.exists():
                rel_src = str(md_file.relative_to(REPO_ROOT))
                broken.setdefault(rel_src, []).append(raw_target)

    if broken:
        print("ERROR: Broken relative links found:", file=sys.stderr)
        for src, targets in broken.items():
            for t in targets:
                print(f"  - {src} -> {t}", file=sys.stderr)
        return 1

    print(f"OK: Checked relative links across {len(files_to_check)} Markdown files.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build & verify Apple Duo prompt packs.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify generated prompt packs match SKILL.md and references/*.md",
    )
    parser.add_argument(
        "--check-links",
        action="store_true",
        help="Verify relative links in source Markdown files",
    )
    parser.add_argument(
        "--check-all",
        action="store_true",
        help="Run both --check and --check-links",
    )
    args = parser.parse_args()

    exit_code = 0
    if args.check_all:
        exit_code |= build_or_check(check_only=True)
        exit_code |= check_markdown_links()
        return exit_code

    if args.check:
        exit_code |= build_or_check(check_only=True)
    if args.check_links:
        exit_code |= check_markdown_links()

    if not args.check and not args.check_links:
        exit_code |= build_or_check(check_only=False)

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
