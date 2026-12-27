# 📱 iPhone Duo Design & Engineering Conversion — Triad Agent Skill

> **Audience**: Product Managers · UX/UI Designers · iOS Engineers · QA
> **Scope**: Auditing, redesigning, implementing, and testing iOS apps for **iPhone Duo** (dual-display foldable)
> **Stacks**: Native iOS (**SwiftUI & UIKit** primary) + **Hybrid / Cross-Platform** support (WKWebView, React Native, Flutter)
> **Source**: [Apple HIG — Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)

---

## What Is This?

An **Apple Duo Triad Agent Skill** built as structured Markdown knowledge + modular role-based prompt packs for AI assistants (Claude, ChatGPT, Cursor, Antigravity, etc.).

It aligns **Product, Design, Engineering, and QA** around a single workflow and a shared **[Unified Screen Transformation Spec](./references/screen-spec-template.md)** — whether you are just kicking off discovery or **already actively coding** in a sprint.

---

## Quick Start by Role (Already Coding? Start Here!)

Pick the lean **Role Pack** for your job instead of pasting the entire 125 KB mega-prompt, then copy a ready-to-use prompt from [`prompts/quick-prompts.md`](./prompts/quick-prompts.md):

| Role | What to Attach / Load | Accepted Inputs | What You Get |
|---|---|---|---|
| **🤝 Triad (Screen Kickoff)** | [`prompts/triad-kickoff-pack.md`](./prompts/triad-kickoff-pack.md) | 1–2 screenshots, Figma exports, or code | **Unified Screen Transformation Spec** (Prod + Design + Dev + QA in 1 doc) |
| **📊 Product (PM / PO)** | [`prompts/pm-pack.md`](./prompts/pm-pack.md) | 5–8 app screenshots (portrait & landscape) | Phase 1 Audit Report → Draft PRD → MoSCoW User Stories → Phasing Roadmap |
| **🎨 Design (UX / UI)** | [`prompts/design-pack.md`](./prompts/design-pack.md) | Screenshots or Figma PNG/JPG exports | 5-Pose Layout Specs, Vertical Side Rail & Icon Audit, Before → After diagrams |
| **💻 Dev (Active Coding)** | [`prompts/dev-pack.md`](./prompts/dev-pack.md) | SwiftUI/UIKit code, PR diffs, or hybrid screens | Duo PR/Code Audit, Split/Arrangement migration, State & Telemetry contracts |
| **🧪 QA** | [`prompts/qa-pack.md`](./prompts/qa-pack.md) | Screen Spec, PR summary, or bug list | 5-Pose Test Matrix, Transition Stress Tests, A11y checks & Severity Triage |

> 💡 **Using Claude Projects / Custom GPTs / Cursor?**
> Upload [`SKILL.md`](./SKILL.md) as system instructions and attach the `references/` folder as project knowledge. Or use the auto-generated [`apple_duo_mega_prompt.md`](./apple_duo_mega_prompt.md) if your tool only accepts a single prompt.

---

## Repository Structure

```text
Apple-Duo-Design/
├── SKILL.md                           — Multi-role Triad entrypoint (Triad / PM / Design / Dev / QA)
├── README.md                          — Overview & role-based quick start
├── apple_duo_mega_prompt.md           — Auto-generated full bundle (all 16 references)
├── references/                        — Source-of-truth knowledge base (16 docs)
│   ├── screen-spec-template.md        — Unified Prod × Design × Dev × QA spec per screen
│   ├── hig-summary.md                 — Apple HIG for iPhone Duo (device anatomy, poses, vertical rail)
│   ├── design-system-guide.md         — Adaptive breakpoints, spacing/fold tokens, typography & components
│   ├── vertical-rail-design-guide.md  — Rail anatomy, 5-second icon test, priority & FAB/CTA fixes
│   ├── figma-handoff-guide.md         — Figma Variables/Modes, Auto Layout rules & Annotation Kit
│   ├── app-category-guide.md          — Conversion profiles across 8 app verticals
│   ├── visual-patterns.md             — Before → After transformation diagrams across poses
│   ├── pm-checklist.md                — 30+ audit items across 6 categories + scoring summary
│   ├── audit-report-template.md       — Standardized Phase 1 Audit Report & 🔴/🟡/🟢 rules
│   ├── prd-template.md                — 8-section PRD with [AUTO]/[PM] markers & KPIs
│   ├── analytics-tracking-plan.md     — Duo telemetry events, Swift helper, dashboards & rollout gates
│   ├── user-stories-catalog.md        — 16 pre-built user stories + app-type selection matrix
│   ├── competitive-analysis.md        — iPhone Duo vs Samsung Z Fold, Pixel Fold & iPad + case studies
│   ├── engineering-handoff.md         — SwiftUI & UIKit patterns, APIs & simulator setup
│   ├── code-audit-guide.md            — Automated code scan usage + Native & Hybrid remediation patterns
│   └── qa-testing-guide.md            — 5-pose matrix, transition stress tests, a11y & edge cases
├── prompts/                           — Ready-to-use prompt library & auto-generated role packs
│   ├── quick-prompts.md               — Copy-paste daily prompts for Triad, PM, Design, Dev & QA
│   ├── triad-kickoff-pack.md          — Auto-generated lean Triad pack
│   ├── pm-pack.md                     — Auto-generated PM pack
│   ├── design-pack.md                 — Auto-generated Design pack
│   ├── dev-pack.md                    — Auto-generated Dev pack (active coding)
│   └── qa-pack.md                     — Auto-generated QA pack
├── tools/
│   └── duo-pose-sandbox.html          — Offline interactive 6-pose & screenshot overlay sandbox
├── templates/
│   ├── ios/
│   │   ├── DuoAdaptiveKit.swift       — SwiftUI tokens, even-col grid, split shell, Face ID gate & #Preview
│   │   └── DuoUIKitHelpers.swift      — UIKit adaptive VC, even-col compositional layout & state restoration
│   └── tests/
│       └── DuoTransitionUITests.swift — Automated XCUITest (persistence, 10x stress, 44pt a11y, AX3)
├── examples/
│   └── ecommerce-duo-conversion.md    — End-to-end Triad worked example (Audit → Spec → Code → QA)
├── scripts/
│   ├── duo_code_audit.py              — Static codebase auditor (SwiftUI/UIKit + RN/Flutter/WebView)
│   ├── export_backlog.py              — Exports user stories to Jira CSV, Linear CSV, or JSON
│   └── build_prompts.py               — Regenerates & verifies all prompt packs + Markdown links
└── .github/workflows/
    └── docs-check.yml                 — CI check enforcing prompt sync & zero broken links
```

---

## Reference Documents Guide

| File | Primary Audience | Purpose |
|---|---|---|
| [`SKILL.md`](./SKILL.md) | **All** | Multi-role entrypoint defining Triad, PM, Design, Dev, and QA workflows |
| [`screen-spec-template.md`](./references/screen-spec-template.md) | **All (Triad)** | Single Source of Truth per screen bridging Prod, Design, Dev & QA |
| [`hig-summary.md`](./references/hig-summary.md) | **All** | Apple HIG translated into actionable rules + outer-display strategy |
| [`design-system-guide.md`](./references/design-system-guide.md) | **Design · Dev** | Breakpoints, adaptive spacing/fold tokens, typography, touch targets & component matrix |
| [`vertical-rail-design-guide.md`](./references/vertical-rail-design-guide.md) | **Design · PM · Dev** | Vertical Side Rail anatomy, 5-second icon test, priority matrix, bar compression & FAB/CTA fixes |
| [`figma-handoff-guide.md`](./references/figma-handoff-guide.md) | **Design · Dev** | Figma Variables/Modes, Auto Layout rules, Handoff Annotation Kit & AI export conventions |
| [`app-category-guide.md`](./references/app-category-guide.md) | **PM · Design** | Top 3 Duo concerns & "Wow Factor" profiles for 8 app verticals |
| [`visual-patterns.md`](./references/visual-patterns.md) | **PM · Design** | 7 Before → After layout diagrams (Rail, Split, Multi-col, Arrangement, Laptop, Tent, Even Grid) |
| [`pm-checklist.md`](./references/pm-checklist.md) | **PM · QA** | Screen-by-screen audit across 6 categories with readiness scoring |
| [`audit-report-template.md`](./references/audit-report-template.md) | **PM · Lead** | Standardized audit output template with 🔴/🟡/🟢 severity rules |
| [`prd-template.md`](./references/prd-template.md) | **PM** | Fill-in PRD: Executive Summary → Features → Dependencies → KPIs → Phasing → Risks |
| [`analytics-tracking-plan.md`](./references/analytics-tracking-plan.md) | **PM · Dev · Data** | Low-cardinality Duo telemetry events, Swift protocol, dashboard KPIs & rollout guardrails |
| [`user-stories-catalog.md`](./references/user-stories-catalog.md) | **PM · Dev · QA** | 16 user stories across 7 categories with acceptance criteria + app-type matrix |
| [`competitive-analysis.md`](./references/competitive-analysis.md) | **PM · Design** | Comparison vs Samsung Z Fold, Pixel Fold, iPad + 5 real foldable case studies |
| [`engineering-handoff.md`](./references/engineering-handoff.md) | **Dev** | SwiftUI & UIKit code patterns, API reference & Duo Simulator commands |
| [`code-audit-guide.md`](./references/code-audit-guide.md) | **Dev** | `duo_code_audit.py` usage + Native SwiftUI/UIKit & Hybrid (WKWebView/RN/Flutter) fixes |
| [`qa-testing-guide.md`](./references/qa-testing-guide.md) | **QA · Dev** | Full test matrix covering all 5 poses, rapid fold/unfold, VoiceOver, performance & edge cases |
| [`ecommerce-duo-conversion.md`](./examples/ecommerce-duo-conversion.md) | **All (Onboarding)** | Full end-to-end worked example (ShopFlow iOS — SwiftUI + UIKit + WKWebView) |

---

## Interactive Tools, Starter Kits & CLI Utilities

### 1. Interactive iPhone Duo Pose & Layout Sandbox
Open [`tools/duo-pose-sandbox.html`](./tools/duo-pose-sandbox.html) directly in any browser (works 100% offline) during Design Critiques or Sprint Grooming to:
- Switch live across all **6 poses** (Outer Portrait/Landscape, Open Flat, Book ~120°, Laptop ~90°, Tent),
- Toggle **Vertical Side Rail**, **Fold Exclusion Zone**, **Inner Camera**, **640pt Reading Max-Width**, and simulate the 🔴 **Odd 3-Col Grid Bug**,
- **Drag & drop real app screenshots** onto the Duo canvas to inspect rail collisions and fold alignment.

### 2. Native iOS Starter Kit & Automated XCUITest Templates
- SwiftUI drop-in kit: [`templates/ios/DuoAdaptiveKit.swift`](./templates/ios/DuoAdaptiveKit.swift) (`DuoDesignTokens`, `DuoReadingContainer`, `DuoEvenColumnGrid`, `DuoMasterDetailShell`, `DuoBiometricSessionGate`, `DuoPosePreview`)
- UIKit drop-in kit: [`templates/ios/DuoUIKitHelpers.swift`](./templates/ios/DuoUIKitHelpers.swift) (`DuoAdaptiveViewController`, `DuoCollectionLayoutFactory`, `DuoSplitControllerFactory`, `DuoStateRestorable`)
- Automated QA test suite: [`templates/tests/DuoTransitionUITests.swift`](./templates/tests/DuoTransitionUITests.swift)

### 3. Automated Codebase Audit & Jira/Linear Backlog Export

```bash
# 1. Scan an active iOS (SwiftUI/UIKit) or Hybrid/Cross-Platform repo
python3 scripts/duo_code_audit.py /path/to/your-ios-app --output duo-code-audit.md

# Enforce CI gate (fails with exit code 2 if any 🔴 Breaking pattern exists)
python3 scripts/duo_code_audit.py /path/to/your-ios-app --fail-on-breaking

# 2. Export tailored Duo User Stories straight into Jira or Linear
python3 scripts/export_backlog.py --app-type ecommerce --format jira --output duo-jira.csv
python3 scripts/export_backlog.py --app-type messaging --format linear --output duo-linear.csv
```

---

## iPhone Duo — Key Facts for the Team

| Attribute | Details |
|---|---|
| **Displays** | Outer (compact width, phone-like) + Inner (regular width, tablet-like) |
| **Hinge & Poses** | Center fold supporting Closed, Open Flat, Book, Laptop (~90°), and Tent poses |
| **#1 UX Change** | Tab bars & toolbars move to a **vertical side rail** (icons must work without text labels) |
| **#1 UX Opportunity** | Master-detail flows expand to **Split View**; secondary content pairs via **ArrangementView** |
| **#1 Engineering Risk** | State loss on Outer ↔ Inner resize, hardcoded widths (`UIScreen.main.bounds`), odd-column grids bisected by fold |
| **Launch Target** | iOS 27.1+ / Xcode 27 (based on Apple HIG published September 9, 2026) |

---

## Conversion Strategy: 3 Phases

```text
┌─────────────────────┐    ┌─────────────────────┐    ┌─────────────────────┐
│   PHASE A: LAUNCH   │───▶│  PHASE B: ENHANCE   │───▶│  PHASE C: DELIGHT   │
│                     │    │                     │    │                     │
│ Fix 🔴 Breaking     │    │ NavigationSplitView │    │ Fold-aware features │
│ Vertical Side Rail  │    │ ArrangementView     │    │ Book/Laptop/Tent UX │
│ State persistence   │    │ Even-column grids   │    │ Ecosystem synergy   │
│                     │    │                     │    │                     │
│ Ship with Duo launch│    │ 1-2 sprints after   │    │ Next quarter        │
└─────────────────────┘    └─────────────────────┘    └─────────────────────┘
```

---

## Maintaining & Syncing Prompt Packs

**Never edit `apple_duo_mega_prompt.md` or `prompts/*-pack.md` directly.**
Always edit [`SKILL.md`](./SKILL.md) or files under `references/`, then run:

```bash
# Regenerate apple_duo_mega_prompt.md and all role packs in prompts/
python3 scripts/build_prompts.py

# Verify prompt packs are in sync and all Markdown links are valid (same check run in CI)
python3 scripts/build_prompts.py --check-all
```

---

## Essential Apple Resources

- 📖 [Designing for iPhone Duo (HIG)](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)
- 🎬 [Design for iPhone Duo (Video)](https://developer.apple.com/videos/play/tech-talks/111466)
- 🎬 [Raise the bar with iPhone Duo (Video)](https://developer.apple.com/videos/play/tech-talks/111462)
- 🎬 [Strike a pose with adaptive layouts (Video)](https://developer.apple.com/videos/play/tech-talks/111463)
- 📐 [Apple Design Resources](https://developer.apple.com/design/resources/)

---

*Skill version: 3.0 (Complete Triad Toolkit — Prod · Design · Dev · QA)*
*Based on Apple HIG published September 9, 2026*
