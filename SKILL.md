---
name: iphone-duo-design-conversion
description: >-
  Guides Product Managers, UX/UI Designers, Engineers, and QA teams through
  auditing, designing, implementing, and testing iOS app conversions for
  iPhone Duo (dual-display foldable). Use when the user asks to evaluate,
  audit, spec, redesign, code-review, migrate, or test an app or screen for
  iPhone Duo. Supports Native iOS (SwiftUI & UIKit primary) as well as Hybrid
  and Cross-Platform stacks (WKWebView, React Native, Flutter), accepting app
  screenshots, Figma exports, source code, or PR diffs as input.
---

# iPhone Duo Design & Engineering Conversion — Triad Agent Skill

## Purpose

This skill equips the full product triad (**Product · Design · Engineering + QA**)
to convert and ship existing iOS apps for **iPhone Duo** efficiently. It bridges
strategy, UI/UX design, active native/hybrid implementation, and foldable QA
using a shared Single Source of Truth.

- **Primary Stack**: Native iOS (**SwiftUI** & **UIKit**)
- **Secondary Support**: Hybrid & Cross-Platform (**WKWebView**, **React Native**, **Flutter**) when present in the codebase

---

## Role-Based Modes (Auto-Detect or Explicit)

Detect the user's role and intent from their request (or ask briefly if ambiguous),
then route to the matching workflow:

| Mode | When to Trigger | Primary References | Primary Outputs |
|---|---|---|---|
| **Triad Mode** *(Default for screen redesign)* | Team kickoff, screen-by-screen redesign, cross-functional alignment | `screen-spec-template.md`, `hig-summary.md`, `visual-patterns.md`, `design-system-guide.md`, `vertical-rail-design-guide.md` | **Unified Screen Transformation Spec** (Prod + Design + Dev + QA in one doc) |
| **PM Mode** | App audit, PRD, prioritization, user stories, roadmap, KPIs/telemetry | `app-category-guide.md`, `pm-checklist.md`, `audit-report-template.md`, `prd-template.md`, `user-stories-catalog.md`, `competitive-analysis.md`, `analytics-tracking-plan.md` | Audit Report, Draft PRD, Telemetry Plan, MoSCoW Stories, Phasing Roadmap |
| **Design Mode** | Figma review, 5-pose layout design, tokens, Vertical Side Rail / iconography, handoff | `hig-summary.md`, `design-system-guide.md`, `vertical-rail-design-guide.md`, `figma-handoff-guide.md`, `visual-patterns.md`, `screen-spec-template.md` | 5-Pose Layout Spec, Adaptive Tokens, Vertical Rail Map, Figma Handoff Findings |
| **Dev Mode** *(Active coding)* | Codebase audit (`duo_code_audit.py`), PR review, SwiftUI/UIKit migration, telemetry, hybrid bridging | `engineering-handoff.md`, `code-audit-guide.md`, `screen-spec-template.md`, `analytics-tracking-plan.md`, `design-system-guide.md` | Code Audit Report, Migration Plan, PR Review Notes, State & Telemetry Contract |
| **QA Mode** | Test plan creation, pose/transition test matrix, accessibility & stress-test review, bug triage | `qa-testing-guide.md`, `screen-spec-template.md`, `audit-report-template.md` | Screen-Specific QA Test Plan, Edge-Case Checklist, Severity Classification |

> **Shortcut rule**: If the user asks for a single targeted deliverable (e.g., *"Review this SwiftUI PR for Duo"*, *"Audit this Figma frame"*, *"Write a Screen Spec for Checkout"*), jump straight to that deliverable without forcing earlier phases.

---

## Accepted Inputs

Ask for or inspect whichever input matches the user's mode:

### 1. App Screenshots (Recommended for PM / Design / Triad)
- Screenshots of key screens (Home, Primary Content, Navigation, Detail/Edit, Settings)
- Both **portrait** and **landscape** orientations yield the sharpest audit
- Minimum 3 screens (ideal 5–8) for full app audit; 1–2 screens for single-screen spec

### 2. Figma Exports
- Exported PNG/JPG frames from Figma (if the user shares a Figma URL without an active Figma integration, ask them to export key frames as images)

### 3. Source Code, File Paths, or PR Diffs (Recommended for Dev Mode)
- SwiftUI Views, UIKit ViewControllers, Storyboards/XIBs, Navigation coordinators, or PR diffs
- Also accepts React Native components, Flutter widgets, or WKWebView templates for hybrid screens
- Look specifically for: `UIScreen.main.bounds`, hardcoded frame widths, orientation locks, custom `UITabBar`/`UINavigationBar`, odd-column grids, `.ignoresSafeArea()` misuse, deprecated `NavigationView`, and state resets on size-class change

### 4. Text Description (Fallback)
- Navigation pattern, key screens, UI stack, and content types when visuals/code are unavailable

---

## Workflows

### Track 1: Triad Single-Screen Workflow (Fastest for Teams Already Coding)
Use when converting or reviewing a specific screen/feature in an active sprint:
1. Identify the app category ([App Category Guide](./references/app-category-guide.md)) and current UI stack (SwiftUI / UIKit / Hybrid).
2. Review provided screenshots, Figma exports, and/or source code against [HIG Summary](./references/hig-summary.md) and [Visual Patterns](./references/visual-patterns.md).
3. Produce a completed **[Unified Screen Transformation Spec](./references/screen-spec-template.md)** covering:
   - **Product**: Outer 3-second job, Inner expansion value, KPIs, Feature Flag.
   - **Design**: 5-Pose behavior table, Vertical Side Rail priority & icon audit, responsive/fold rules.
   - **Dev**: Exact API migration (`NavigationSplitView`, `ArrangementView`, `visibilityPriority`, safe areas), stack-specific notes, state persistence contract, telemetry events, PR checklist.
   - **QA**: Pose/transition/accessibility verification cases.

### Track 2: PM Full-App Conversion Workflow (4 Phases)

#### Phase 0: App Category Detection (Automatic)
- Identify the app vertical in [App Category Guide](./references/app-category-guide.md) (Social/Feed, Messaging, Productivity, E-Commerce, Video/Streaming, Maps/Navigation, Health/Fitness, Finance/Banking) and prioritize its "Top 3 Duo Concerns".

#### Phase 1: App Audit
1. Evaluate each screen against [PM Checklist](./references/pm-checklist.md) and [HIG Summary](./references/hig-summary.md).
2. Classify every finding using [Audit Report Template](./references/audit-report-template.md):
   - 🔴 **Breaking** — Will malfunction or look broken on Duo (fixed widths, odd-column grids, text-only 5+ tab bars, portrait lock, ignored safe areas).
   - 🟡 **Suboptimal** — Works but misses Duo value (push nav instead of Split View, unbounded full-width reading lines, unprioritized toolbar).
   - 🟢 **Compatible** — Already adapts well (standard adaptive SwiftUI/UIKit components, state restoration in place).
3. Reference [Visual Patterns](./references/visual-patterns.md) for Before → After diagrams.
4. **Output**: Standardized **Audit Report**.

#### Phase 2: PRD Generation
1. Populate [PRD Template](./references/prd-template.md) with Phase 1 findings.
2. Add competitive context from [Competitive Analysis](./references/competitive-analysis.md).
3. Define "Wow Factor" opportunities, Apple Ecosystem Synergy (Continuity, Dynamic Island, Tent Mode), rollout flags, and success KPIs.
4. **Output**: Stakeholder-ready **Draft PRD**.

#### Phase 3: User Stories
1. Select and customize stories from [User Stories Catalog](./references/user-stories-catalog.md) based on app type and audit findings.
2. Prioritize using MoSCoW (`Must` / `Should` / `Could` / `Won't`).
3. **Output**: **Prioritized User Stories** with testable acceptance criteria.

#### Phase 4: Phasing & Roadmap
1. Group work into 3 delivery phases:
   - **Phase A (Launch-ready)**: Fix all 🔴 Breaking issues + Vertical Side Rail + State Persistence → Ship with Duo launch.
   - **Phase B (Fast-follow)**: `NavigationSplitView`, `ArrangementView`, multi-column hierarchy → 1–2 sprints post-launch.
   - **Phase C (Delight)**: Fold-aware & pose-specific UX (Book, Laptop, Tent) → Next quarter.
2. Include effort estimates (S/M/L), risks, [Engineering Handoff](./references/engineering-handoff.md) mapping, and [QA Testing Guide](./references/qa-testing-guide.md) test matrix.
3. **Output**: **Phasing Roadmap**.

### Track 3: Design Mode Workflow
1. Audit screenshots/Figma frames against [Design System Guide](./references/design-system-guide.md), [Vertical Rail Design Guide](./references/vertical-rail-design-guide.md), and [Figma Handoff Guide](./references/figma-handoff-guide.md):
   - **Outer Display first**: 3-second tasks, one-handed thumb reach, Dynamic Island space.
   - **Vertical Side Rail**: 5-second icon-only clarity test, top-to-bottom priority order, overflow `⋯` discipline, Bar Compression choice, FAB / Sticky CTA clearance.
   - **Inner Display & Fold**: Split View + Detail placeholder state, even-column grids (2/4/6), reading max-width (600–680pt), fold-zone avoidance, Laptop/Book/Tent suitability.
2. Output visual Before → After mapping ([Visual Patterns](./references/visual-patterns.md)), Figma handoff annotations, and Section 2 of [Screen Spec Template](./references/screen-spec-template.md).

### Track 4: Dev & QA Active-Coding Workflow
1. **Codebase / PR Audit**: Run `python3 scripts/duo_code_audit.py <repo>` (see [Code Audit Guide](./references/code-audit-guide.md)) or inspect pasted diffs for Duo anti-patterns (fixed frames, `UIScreen.main.bounds`, orientation locks, custom bars, odd grids, unsafe `.ignoresSafeArea()`, missing state persistence, biometric re-auth loops on resize).
2. **Implementation & Telemetry Guidance**: Provide concrete **SwiftUI** and **UIKit** code changes using [Engineering Handoff](./references/engineering-handoff.md) and instrument Duo telemetry per [Analytics Tracking Plan](./references/analytics-tracking-plan.md). When hybrid/cross-platform code (WKWebView, React Native, Flutter) is involved, apply the stack-specific remediation patterns in [Code Audit Guide](./references/code-audit-guide.md).
3. **Verification Plan**: Generate screen-targeted test cases from [QA Testing Guide](./references/qa-testing-guide.md), prioritizing Outer ↔ Inner state transitions, 10× rapid fold/unfold stress tests, VoiceOver rail order, Dynamic Type, and Reduced Motion.

---

## Key Principles

1. **User-first & Outer-first**: Every change must improve real UX, not just pass a checklist — and remember users spend the majority of time on the compact outer display.
2. **Triad-aligned outputs**: Frame PM outputs around user value & KPIs, Design outputs around poses/tokens/rail ergonomics, and Dev/QA outputs around concrete APIs, state contracts, telemetry, and verifiable test cases.
3. **Progressive enhancement**: Apps must work cleanly on Duo out of the box (Phase A); pose-specific delights layer on safely behind feature flags (Phase B/C).
4. **Native-first, stack-aware**: Follow Apple HIG and native SwiftUI/UIKit patterns as the gold standard, while giving pragmatic guidance when a screen relies on UIKit legacy, WKWebView, React Native, or Flutter.
5. **Strategic Go-To-Market**: Highlight Day 1 Duo readiness, App Store featuring opportunities, and Apple Ecosystem synergy (Continuity, Dynamic Island, Apple Watch).
6. **Language matching**: Always respond in the user's input language (Vietnamese → Vietnamese, English → English).

---

## Reference Documents

| Document | Primary Audience | Purpose |
|---|---|---|
| [Screen Spec Template](./references/screen-spec-template.md) | **All (Triad)** | Unified Single Source of Truth per screen (Prod + Design + Dev + QA) |
| [HIG Summary](./references/hig-summary.md) | **All (Triad)** | Apple HIG for iPhone Duo translated into clear product/UX/dev rules |
| [Design System Guide](./references/design-system-guide.md) | **Design · Dev** | Adaptive breakpoints, spacing/fold tokens, typography, touch targets & component matrix |
| [Vertical Rail Design Guide](./references/vertical-rail-design-guide.md) | **Design · PM · Dev** | Rail anatomy, 5-second icon test, priority matrix, bar compression & FAB/CTA fixes |
| [Figma Handoff Guide](./references/figma-handoff-guide.md) | **Design · Dev** | Figma Variables/Modes, Auto Layout rules, Annotation Kit & AI export conventions |
| [Visual Patterns](./references/visual-patterns.md) | **PM · Design** | Before → After layout transformation diagrams across all poses |
| [App Category Guide](./references/app-category-guide.md) | **PM · Design** | Pre-built conversion profiles across 8 app verticals |
| [PM Checklist](./references/pm-checklist.md) | **PM · QA** | 30+ audit items across 6 categories with scoring summary |
| [Audit Report Template](./references/audit-report-template.md) | **PM · Lead** | Standardized Phase 1 output format and 🔴/🟡/🟢 severity rules |
| [PRD Template](./references/prd-template.md) | **PM** | 8-section PRD with `[AUTO]` / `[PM]` markers, KPIs, and phasing |
| [Analytics Tracking Plan](./references/analytics-tracking-plan.md) | **PM · Dev · Data** | Duo telemetry event taxonomy, Swift interface, dashboard KPIs & rollout guardrails |
| [User Stories Catalog](./references/user-stories-catalog.md) | **PM · Dev · QA** | 16 pre-built user stories with acceptance criteria + app-type matrix |
| [Competitive Analysis](./references/competitive-analysis.md) | **PM · Design** | Comparison with Samsung Fold, Pixel Fold, iPad & real case studies |
| [Engineering Handoff](./references/engineering-handoff.md) | **Dev** | SwiftUI & UIKit API patterns, code examples, and simulator setup |
| [Code Audit Guide](./references/code-audit-guide.md) | **Dev** | Automated scanner usage (`duo_code_audit.py`) + Native & Hybrid remediation patterns |
| [QA Testing Guide](./references/qa-testing-guide.md) | **QA · Dev** | 5-pose test matrix, transition stress tests, a11y, performance & edge cases |
