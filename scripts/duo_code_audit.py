#!/usr/bin/env python3
"""
Static codebase auditor for iPhone Duo readiness.

Scans Native iOS (Swift, Objective-C, Info.plist, Storyboards) as well as
Hybrid / Cross-Platform code (WKWebView HTML/CSS, React Native, Flutter)
and dependency manifests (Package.swift, Podfile, package.json, pubspec.yaml)
to surface common iPhone Duo breaking issues and refactoring targets.

Usage:
    python3 scripts/duo_code_audit.py /path/to/repo
    python3 scripts/duo_code_audit.py /path/to/repo --output audit.md
    python3 scripts/duo_code_audit.py /path/to/repo --format json
    python3 scripts/duo_code_audit.py /path/to/repo --fail-on-breaking
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Pattern, Sequence, Set, Tuple

DEFAULT_IGNORED_DIRS: Set[str] = {
    ".git",
    ".hg",
    ".svn",
    ".build",
    ".swiftpm",
    ".dart_tool",
    ".gradle",
    ".idea",
    ".vscode",
    "Pods",
    "Carthage",
    "DerivedData",
    "node_modules",
    "build",
    "dist",
    "vendor",
    "__pycache__",
}

TEST_DIR_MARKERS: Tuple[str, ...] = ("Tests", "UITests", "__tests__", "test", "tests")


@dataclass(frozen=True)
class AuditRule:
    rule_id: str
    severity: str  # "BREAKING" | "SUBOPTIMAL"
    stack: str  # "iOS Native" | "React Native" | "Flutter" | "WebView/CSS"
    title: str
    extensions: Tuple[str, ...]
    pattern: Pattern[str]
    recommendation: str
    multiline: bool = False


@dataclass
class Finding:
    rule_id: str
    severity: str
    stack: str
    title: str
    file: str
    line: int
    snippet: str
    recommendation: str


RULES: Sequence[AuditRule] = (
    # --- Native iOS (SwiftUI & UIKit) ---
    AuditRule(
        rule_id="IOS-001",
        severity="BREAKING",
        stack="iOS Native",
        title="Fixed UIScreen.main.bounds assumption",
        extensions=(".swift", ".m", ".mm", ".h"),
        pattern=re.compile(r"\bUIScreen\.main\.(?:native)?[Bb]ounds\b"),
        recommendation="UIScreen.main is deprecated in iOS 26/27. Use GeometryReader, view.bounds, or windowScene?.screen geometry instead.",
    ),
    AuditRule(
        rule_id="IOS-002",
        severity="BREAKING",
        stack="iOS Native",
        title="Portrait-only orientation lock in code",
        extensions=(".swift", ".m", ".mm"),
        pattern=re.compile(
            r"supportedInterfaceOrientations[\s\S]{0,140}?(?:return\s+\.portrait\b|UIInterfaceOrientationMaskPortrait\b)(?![\s\S]{0,60}(?:landscape|all))"
        ),
        recommendation="Allow landscape orientations so iPhone Duo inner display, Laptop, and Tent poses work.",
        multiline=True,
    ),
    AuditRule(
        rule_id="IOS-003",
        severity="BREAKING",
        stack="iOS Native",
        title="Hardcoded screen-scale width (>= 280pt)",
        extensions=(".swift", ".m", ".mm"),
        pattern=re.compile(
            r"(?:\.frame\s*\([^)\n]*\bwidth\s*:\s*(?:2[89]\d|[3-9]\d{2}|1\d{3})\b|widthAnchor\.constraint\s*\(\s*equalToConstant\s*:\s*(?:2[89]\d|[3-9]\d{2}|1\d{3})\b)"
        ),
        recommendation="Replace hardcoded phone widths with fluid constraints or centered maxWidth (e.g. .frame(maxWidth: 640)).",
    ),
    AuditRule(
        rule_id="IOS-004",
        severity="BREAKING",
        stack="iOS Native",
        title="Odd fixed grid column count (bisected by fold)",
        extensions=(".swift",),
        pattern=re.compile(
            r"Array\s*\(\s*repeating\s*:\s*GridItem\s*\((?:[^()]|\([^()]*\))*\)\s*,\s*count\s*:\s*[3579]\b"
        ),
        recommendation="Use adaptive GridItem or compute an EVEN column count (2, 4, 6) so the center hinge does not bisect items.",
    ),
    AuditRule(
        rule_id="IOS-005",
        severity="BREAKING",
        stack="iOS Native",
        title="Custom UITabBar / UINavigationBar subclass or hardcoded height",
        extensions=(".swift", ".m", ".mm"),
        pattern=re.compile(
            r"(?:\bclass\s+\w+\s*:\s*(?:UITabBar|UINavigationBar)\b|@interface\s+\w+\s*:\s*(?:UITabBar|UINavigationBar)\b|tabBar\.frame\.size\.height\s*=)"
        ),
        recommendation="Prefer native TabView / UITabBarController & standard toolbars so Vertical Side Rail adapts automatically.",
    ),
    AuditRule(
        rule_id="IOS-006",
        severity="SUBOPTIMAL",
        stack="iOS Native",
        title="Deprecated NavigationView usage",
        extensions=(".swift",),
        pattern=re.compile(r"\bNavigationView\s*\{"),
        recommendation="Migrate master-detail flows to NavigationSplitView and linear flows to NavigationStack.",
    ),
    AuditRule(
        rule_id="IOS-007",
        severity="SUBOPTIMAL",
        stack="iOS Native",
        title="Unscoped ignoresSafeArea() risks fold/rail overlap",
        extensions=(".swift",),
        pattern=re.compile(r"(?:\.ignoresSafeArea\s*\(\s*\)|\.edgesIgnoringSafeArea\s*\(\s*\.all\s*\))"),
        recommendation="Restrict ignoresSafeArea() to decorative backgrounds; keep interactive controls inside safeAreaInsets.",
    ),
    AuditRule(
        rule_id="IOS-008",
        severity="SUBOPTIMAL",
        stack="iOS Native",
        title="Text-only TabBar item (truncates in Vertical Side Rail)",
        extensions=(".swift",),
        pattern=re.compile(
            r"(?:\.tabItem\s*\{\s*Text\s*\([^)]*\)\s*\}|\bTab\s*\(\s*\"[^\"]+\"\s*\)\s*\{|UITabBarItem\s*\([^)]*image\s*:\s*nil)"
        ),
        recommendation="Provide a clear SF Symbol icon (Tab(..., systemImage:) or Label(..., systemImage:)) and explicit accessibilityLabel.",
        multiline=True,
    ),
    AuditRule(
        rule_id="IOS-009",
        severity="SUBOPTIMAL",
        stack="iOS Native",
        title="Biometric auth call — verify it does not re-trigger on fold/unfold",
        extensions=(".swift", ".m", ".mm"),
        pattern=re.compile(r"\bevaluatePolicy\s*\("),
        recommendation="Ensure Face ID / Touch ID is tied to session/background timeout, never size-class or layout resize events.",
    ),
    # --- React Native ---
    AuditRule(
        rule_id="RN-001",
        severity="BREAKING",
        stack="React Native",
        title="Static Dimensions.get() does not react to Outer ↔ Inner resize",
        extensions=(".ts", ".tsx", ".js", ".jsx"),
        pattern=re.compile(r"\bDimensions\.get\s*\(\s*['\"](?:window|screen)['\"]\s*\)"),
        recommendation="Switch to the reactive useWindowDimensions() hook so layouts update dynamically on fold/unfold.",
    ),
    AuditRule(
        rule_id="RN-002",
        severity="BREAKING",
        stack="React Native",
        title="Portrait orientation lock in React Native",
        extensions=(".ts", ".tsx", ".js", ".jsx"),
        pattern=re.compile(r"(?:\blockToPortrait\s*\(|OrientationLock\.PORTRAIT\b)"),
        recommendation="Remove global portrait locks so iPhone Duo inner landscape and tabletop poses work.",
    ),
    # --- Flutter ---
    AuditRule(
        rule_id="FL-001",
        severity="BREAKING",
        stack="Flutter",
        title="Portrait orientation lock in Flutter",
        extensions=(".dart",),
        pattern=re.compile(
            r"setPreferredOrientations\s*\(\s*(?:const\s*)?\[(?:(?!landscape)[^\]])*portrait(?:Up|Down)(?:(?!landscape)[^\]])*\]\s*\)",
            re.DOTALL,
        ),
        recommendation="Allow landscape orientations alongside portrait in SystemChrome.setPreferredOrientations.",
        multiline=True,
    ),
    AuditRule(
        rule_id="FL-002",
        severity="SUBOPTIMAL",
        stack="Flutter",
        title="MediaQuery.of(context).size usage (check adaptive & hinge awareness)",
        extensions=(".dart",),
        pattern=re.compile(r"\bMediaQuery\.of\s*\(\s*context\s*\)\.size\b"),
        recommendation="Use MediaQuery.sizeOf(context) + LayoutBuilder and check MediaQuery.displayFeaturesOf(context) for fold bounds.",
    ),
    # --- WebView / HTML / CSS ---
    AuditRule(
        rule_id="WEB-001",
        severity="SUBOPTIMAL",
        stack="WebView/CSS",
        title="Viewport meta tag missing viewport-fit=cover or hardcoded width",
        extensions=(".html", ".htm"),
        pattern=re.compile(
            r"<meta\b[^>]*name=[\"']viewport[\"'][^>]*>",
            re.IGNORECASE,
        ),
        recommendation="Ensure viewport includes width=device-width, initial-scale=1, viewport-fit=cover for Duo safe areas.",
    ),
    AuditRule(
        rule_id="WEB-002",
        severity="SUBOPTIMAL",
        stack="WebView/CSS",
        title="Hardcoded iPhone pixel width in CSS",
        extensions=(".css", ".scss", ".less"),
        pattern=re.compile(r"(?<![a-zA-Z-])width\s*:\s*(?:375|390|393|414|428|430)px\b"),
        recommendation="Replace fixed phone widths with fluid % / max-width containers and CSS env(safe-area-inset-*).",
    ),
)

# High-risk third-party UI SDK patterns in dependency manifests
RISKY_SDKS: Sequence[Tuple[str, str]] = (
    ("FloatingPanel", "Custom bottom sheet — verify fold avoidance and dynamic detents."),
    ("PanModal", "Custom modal presentation — verify Duo inner display sizing & fold avoidance."),
    ("ESTabBarController", "Custom tab bar — may conflict with Vertical Side Rail."),
    ("GoogleMaps", "Map SDK — verify viewport density and Split View resizing."),
    ("Mapbox", "Map SDK — verify viewport density and fold safe areas."),
    ("react-native-orientation-locker", "Orientation locker — check for global portrait locks."),
    ("react-native-webview", "Hybrid WebView — verify resize events don't reload form state."),
    ("webview_flutter", "Hybrid WebView — verify viewport-fit=cover and resize state persistence."),
)

DEPENDENCY_FILES: Set[str] = {
    "Package.swift",
    "Podfile",
    "package.json",
    "pubspec.yaml",
}


def should_skip_dir(dir_name: str, include_tests: bool) -> bool:
    if dir_name in DEFAULT_IGNORED_DIRS:
        return True
    if not include_tests:
        if dir_name in TEST_DIR_MARKERS or dir_name.endswith(("Tests", "UITests")):
            return True
    return False


def iter_source_files(root: Path, include_tests: bool) -> Iterable[Path]:
    if root.is_file():
        yield root
        return
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel_parts = path.relative_to(root).parts[:-1]
        if any(should_skip_dir(part, include_tests) for part in rel_parts):
            continue
        yield path


def line_number_at(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def snippet_at(lines: List[str], line_no: int) -> str:
    idx = max(0, min(line_no - 1, len(lines) - 1))
    return lines[idx].strip()[:140]


def check_info_plist(path: Path, rel_path: str) -> List[Finding]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    findings: List[Finding] = []
    match = re.search(
        r"<key>\s*UISupportedInterfaceOrientations\s*</key>\s*<array>([\s\S]*?)</array>",
        text,
    )
    if match:
        block = match.group(1)
        has_portrait = "UIInterfaceOrientationPortrait" in block
        has_landscape = "UIInterfaceOrientationLandscape" in block
        if has_portrait and not has_landscape:
            ln = line_number_at(text, match.start())
            findings.append(
                Finding(
                    rule_id="IOS-010",
                    severity="BREAKING",
                    stack="iOS Native",
                    title="Info.plist locks app to portrait orientation only",
                    file=rel_path,
                    line=ln,
                    snippet="UISupportedInterfaceOrientations contains only Portrait",
                    recommendation="Add UIInterfaceOrientationLandscapeLeft and UIInterfaceOrientationLandscapeRight for Duo inner display.",
                )
            )
    return findings


def check_dependency_manifest(path: Path, rel_path: str) -> List[Finding]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    findings: List[Finding] = []
    for sdk_name, note in RISKY_SDKS:
        for match in re.finditer(re.escape(sdk_name), text):
            ln = line_number_at(text, match.start())
            findings.append(
                Finding(
                    rule_id="SDK-001",
                    severity="SUBOPTIMAL",
                    stack="Dependencies",
                    title=f"Third-party UI SDK requires Duo verification: {sdk_name}",
                    file=rel_path,
                    line=ln,
                    snippet=snippet_at(lines, ln),
                    recommendation=note,
                )
            )
            break  # Report once per manifest per SDK
    return findings


def scan_path(target: Path, include_tests: bool) -> Tuple[List[Finding], int]:
    findings: List[Finding] = []
    files_scanned = 0
    base = target if target.is_dir() else target.parent

    for file_path in iter_source_files(target, include_tests):
        rel = str(file_path.relative_to(base))
        name = file_path.name
        ext = file_path.suffix.lower()

        if name == "Info.plist":
            files_scanned += 1
            findings.extend(check_info_plist(file_path, rel))
            continue

        if name in DEPENDENCY_FILES:
            files_scanned += 1
            findings.extend(check_dependency_manifest(file_path, rel))
            # Package.swift is also a .swift file, skip UI rules on it
            continue

        matching_rules = [r for r in RULES if ext in r.extensions]
        if not matching_rules:
            continue

        files_scanned += 1
        try:
            text = file_path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        lines = text.splitlines()

        for rule in matching_rules:
            if rule.rule_id == "WEB-001":
                for match in rule.pattern.finditer(text):
                    tag = match.group(0)
                    ln = line_number_at(text, match.start())
                    line_text = snippet_at(lines, ln)
                    if "duo-audit-ignore" in line_text:
                        continue
                    has_cover = "viewport-fit=cover" in tag.lower()
                    has_fixed_w = bool(re.search(r"width\s*=\s*\d{3,4}", tag, re.IGNORECASE))
                    if not has_cover or has_fixed_w:
                        findings.append(
                            Finding(
                                rule_id=rule.rule_id,
                                severity=rule.severity,
                                stack=rule.stack,
                                title=rule.title,
                                file=rel,
                                line=ln,
                                snippet=line_text,
                                recommendation=rule.recommendation,
                            )
                        )
                continue

            if rule.multiline:
                for match in rule.pattern.finditer(text):
                    ln = line_number_at(text, match.start())
                    line_text = snippet_at(lines, ln)
                    if line_text.startswith(("//", "*", "/*", "#")) or "duo-audit-ignore" in line_text:
                        continue
                    findings.append(
                        Finding(
                            rule_id=rule.rule_id,
                            severity=rule.severity,
                            stack=rule.stack,
                            title=rule.title,
                            file=rel,
                            line=ln,
                            snippet=line_text,
                            recommendation=rule.recommendation,
                        )
                    )
            else:
                for idx, line in enumerate(lines, start=1):
                    stripped = line.lstrip()
                    if stripped.startswith(("//", "*", "/*", "#")) or "duo-audit-ignore" in line:
                        continue
                    if rule.pattern.search(line):
                        findings.append(
                            Finding(
                                rule_id=rule.rule_id,
                                severity=rule.severity,
                                stack=rule.stack,
                                title=rule.title,
                                file=rel,
                                line=idx,
                                snippet=line.strip()[:140],
                                recommendation=rule.recommendation,
                            )
                        )

    return findings, files_scanned


def render_markdown(
    target: Path, findings: List[Finding], files_scanned: int, max_per_rule: int
) -> str:
    breaking = [f for f in findings if f.severity == "BREAKING"]
    suboptimal = [f for f in findings if f.severity == "SUBOPTIMAL"]

    if len(breaking) == 0 and len(suboptimal) <= 2:
        rating = "🟢 Duo-Ready (Low static code debt)"
    elif len(breaking) <= 3:
        rating = "🟡 Needs Work (Fix 🔴 Breaking code patterns before Phase A launch)"
    else:
        rating = "🔴 Major Rework (Multiple 🔴 Breaking layout/orientation patterns detected)"

    out: List[str] = [
        "# iPhone Duo — Automated Codebase Audit Report",
        "",
        f"- **Target**: `{target}`",
        f"- **Files Scanned**: `{files_scanned}`",
        f"- **Readiness Rating**: {rating}",
        f"- **Findings**: `{len(breaking)}` 🔴 Breaking · `{len(suboptimal)}` 🟡 Suboptimal",
        "",
    ]

    if not findings:
        out.append("No static iPhone Duo anti-patterns detected. Proceed to Duo Simulator pose & transition QA.")
        return "\n".join(out) + "\n"

    # Summary by Rule
    grouped: Dict[str, List[Finding]] = {}
    for f in findings:
        grouped.setdefault(f.rule_id, []).append(f)

    out.extend(
        [
            "## Summary by Rule",
            "",
            "| Rule | Severity | Stack | Issue | Count |",
            "|---|---|---|---|---:|",
        ]
    )
    sorted_groups = sorted(
        grouped.items(),
        key=lambda kv: (0 if kv[1][0].severity == "BREAKING" else 1, kv[0]),
    )
    for rule_id, items in sorted_groups:
        first = items[0]
        badge = "🔴 Breaking" if first.severity == "BREAKING" else "🟡 Suboptimal"
        out.append(f"| `{rule_id}` | {badge} | {first.stack} | {first.title} | {len(items)} |")

    out.extend(["", "## Detailed Findings", ""])
    for rule_id, items in sorted_groups:
        first = items[0]
        badge = "🔴 Breaking" if first.severity == "BREAKING" else "🟡 Suboptimal"
        out.append(f"### `{rule_id}` — {first.title} ({badge} · {len(items)} hits)")
        out.append(f"- **Recommendation**: {first.recommendation}")
        out.append("")
        shown = items[:max_per_rule]
        for item in shown:
            safe_snip = item.snippet.replace("`", "'")
            out.append(f"- `{item.file}:{item.line}` — `{safe_snip}`")
        if len(items) > max_per_rule:
            out.append(f"- *... and {len(items) - max_per_rule} more occurrences (rerun with higher `--max-examples-per-rule`)*")
        out.append("")

    out.extend(
        [
            "## Suggested Next Step",
            "",
            "1. Share this report with Product & Design during Sprint Grooming.",
            "2. Attach this report + key source files to `prompts/dev-pack.md` to generate targeted Phase A refactor PRs.",
            "3. Verify each fixed screen against `references/qa-testing-guide.md` on the iPhone Duo Simulator.",
        ]
    )
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Static codebase scanner for iPhone Duo readiness (Native iOS + Hybrid/Cross-Platform)."
    )
    parser.add_argument("target", type=Path, help="Path to repository directory or source file to audit")
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format (default: markdown)",
    )
    parser.add_argument("--output", type=Path, help="Optional file path to write report")
    parser.add_argument(
        "--include-tests",
        action="store_true",
        help="Include test directories in the scan",
    )
    parser.add_argument(
        "--max-examples-per-rule",
        type=int,
        default=25,
        help="Maximum findings shown per rule in Markdown output (default: 25)",
    )
    parser.add_argument(
        "--fail-on-breaking",
        action="store_true",
        help="Exit with code 2 if any 🔴 Breaking findings are detected (for CI gates)",
    )
    args = parser.parse_args()

    if not args.target.exists():
        print(f"ERROR: Target path does not exist: {args.target}", file=sys.stderr)
        return 1

    findings, files_scanned = scan_path(args.target, include_tests=args.include_tests)

    if args.format == "json":
        payload = {
            "target": str(args.target),
            "files_scanned": files_scanned,
            "summary": {
                "breaking": sum(1 for f in findings if f.severity == "BREAKING"),
                "suboptimal": sum(1 for f in findings if f.severity == "SUBOPTIMAL"),
            },
            "findings": [asdict(f) for f in findings],
        }
        rendered = json.dumps(payload, indent=2) + "\n"
    else:
        rendered = render_markdown(
            args.target,
            findings,
            files_scanned,
            max_per_rule=args.max_examples_per_rule,
        )

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Wrote audit report to {args.output}")
    else:
        print(rendered, end="")

    if args.fail_on_breaking and any(f.severity == "BREAKING" for f in findings):
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
