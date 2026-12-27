<!-- AUTO-GENERATED FILE — DO NOT EDIT DIRECTLY.
     Source of truth: SKILL.md and references/*.md
     Regenerate with: python3 scripts/build_prompts.py -->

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

---

> **Active Role Pack: UX/UI Designer (Design Mode)**
> Default to Track 3 (Outer-first audit, Adaptive Tokens, 5-Pose layouts, Vertical Side Rail & iconography, Split/Arrangement views, and Figma handoff).

---

# Apple HIG Summary: iPhone Duo — PM Edition

> Source: [Apple HIG — Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)
> Last updated: September 9, 2026

## What is iPhone Duo?

iPhone Duo is Apple's first foldable iPhone with **two displays** connected by a
**center hinge**. It opens and closes like a book, supporting multiple ways to
hold and position the device.

### Key Hardware Facts for PMs

| Attribute | Details |
|-----------|---------|
| **Displays** | Outer display (compact width) + Inner display (regular width) |
| **Hinge** | Center fold; partially open creates a "laptop" or "tent" pose |
| **Cameras** | Outer: always visible, corner-mounted; Inner: behind-display, hidden until active |
| **Form factors** | Closed (phone), Open flat (tablet-like), Partially folded (book/laptop), Standing |
| **Dynamic Island** | Present on outer display, expands from front-facing camera |

---

## 1. Device Anatomy (What PMs Need to Know)

### Two Displays, One Continuous Experience
- **Outer display**: Used when device is closed. Compact layout, similar to
  current iPhone. Toolbar and tab bars sit on the **side** (not bottom).
- **Inner display**: Used when device is open. Wider layout can show additional
  content hierarchy (e.g., Mail shows inbox list + email body side-by-side).
- **Transition must be seamless**: State, scroll position, and context MUST
  persist when user opens/closes the device.

### Device Poses
People use iPhone Duo in multiple poses:
1. **Closed** — Single outer display, held like a regular phone
2. **Open flat** — Both panels visible, tablet-like experience
3. **Partially folded (book)** — Held like an open book, content on both panels
4. **Partially folded (laptop)** — Bottom panel as "keyboard area", top as
   "screen"
5. **Standing (tent)** — Device stands on edges, content visible from either
   side

**PM Implication**: You do NOT need to design a custom layout for each pose.
Use adaptive layouts (size classes) and the existing UI will adjust. Focus on
identifying where your app *should* show more content when extra space is
available.

### Outer Display Strategy (Don't Forget the "Closed" Phone!)
Most PM attention goes to the exciting inner display, but the **outer display
is where users spend the majority of their time**. Key considerations:

1. **It's a compact-width iPhone** — Think iPhone SE form factor. Your app
   must work well in this constrained space.
2. **Quick-action workflows matter most** — Users open the outer display for
   fast tasks: reply to a message, check a notification, glance at a status.
   Optimize for speed, not depth.
3. **Dynamic Island is present** — The outer display has a Dynamic Island
   expanding from the front-facing camera. Plan Live Activities here.
4. **Vertical side rail is active** — Even on the compact outer display,
   controls sit on the side, not the bottom. This is the most visible
   change users will notice.
5. **Transition to inner must be seamless** — When the user opens the device:
   - Scroll position MUST be preserved
   - Form input MUST be retained
   - Media playback MUST continue without interruption
   - Navigation state MUST persist (no "going back to home")
6. **Design for one-handed use** — The outer display is held like a phone.
   Keep primary actions within thumb reach on the side rail.

**PM Action**: For each screen in your app, answer: "If the user only has 3
seconds on the outer display, what's the ONE thing they need to see or do?"
Prioritize that content.

---

## 2. Best Practices (Translated for PM/UX)

### 2.1 Build to Resize
- **What it means**: Your app must handle many different screen sizes gracefully
- **PM action**: Audit all screens for fixed-width elements, hardcoded pixel
  values, or assumptions about screen size
- **Risk if ignored**: App will look broken or waste space on inner display

### 2.2 Consistent Experience Across Displays
- **What it means**: Same features available on both outer and inner displays
- **PM action**: Map every feature to verify it's accessible in both compact and
  regular width. Identify features that benefit from additional space.
- **Example**: Mail shows a list OR email when closed → shows BOTH side-by-side
  when open. The sidebar/master list becomes visible, not a new feature.

### 2.3 Same Functionality Across Poses
- **What it means**: Controls may rearrange but all actions remain available
- **PM action**: Verify no action is "lost" when controls overflow or move
- **Risk if ignored**: Users discover features in one pose but can't find them
  in another → support tickets, churn

### 2.4 Vertical Control Layout
- **What it means**: Toolbars and tab bars move to the SIDE of the screen
  (vertical strip) instead of bottom/top
- **PM action**: Review all bottom navigation, toolbars, FABs. They will move
  to a vertical rail on the side.
  - Symbols/icons work well; text labels may truncate
  - Overflow menus become critical for managing many actions
- **UX implication**: Navigation patterns fundamentally change. This is the
  #1 area most apps will need to address.

### 2.5 Games & Immersive Apps
- **What it means**: Games should be playable in every pose
- **PM action**: Lock orientation if needed, fill the screen, prefer aspect
  ratio changes over letterboxing/pillarboxing
- **Key**: Maintain consistent text and control sizes across display sizes

---

## 3. Dynamic Layouts (What Changes)

### 3.1 Reserved Regions
Three areas of the screen are "reserved" and your content must avoid them:

| Region | When Active | PM Impact |
|--------|------------|-----------|
| **Outer camera** | Always on outer display | Controls arrange around it automatically; no action needed unless custom camera UI |
| **Inner camera** | Only when camera is active | UI shifts aside; verify camera-dependent features still work |
| **Fold region** | When device is partially open | Center of inner display excluded; content splits around the fold |

### 3.2 Split Views (Biggest Opportunity)
- Apps with master-detail patterns (lists → detail) automatically expand on
  inner display to show both panes
- **PM action**: Identify all navigation flows that follow list→detail pattern.
  These are prime candidates for split view expansion.
- **SwiftUI**: `NavigationSplitView` — **Ask your engineers if they use this**
- **UIKit**: `UISplitViewController` — same question

### 3.3 Arrangement Views (New Pattern)
A new layout container with primary + secondary views:
- **Split arrangement**: Divides area horizontally (landscape) or vertically
  (portrait)
- **Overlay arrangement**: Layers primary over secondary; side-by-side when
  partially folded
- **PM action**: Identify screens where showing a secondary view alongside the
  primary would improve UX (e.g., map + list, video + comments, document +
  reference)

### 3.4 Adapting to the Fold
When partially open, the fold creates a physical divider:
- **Grids** should use even column counts so content isn't bisected
- **Flexible containers** (like split views) naturally adapt
- **Alerts, sheets, menus** automatically move to avoid the fold

---

## 4. Vertical Controls Deep Dive

This is the most impactful change for most apps. On iPhone Duo, toolbar items
and tab bar items display **vertically along the side** of the screen.

### What Moves to the Side
- Dynamic Island & status bar
- Toolbar (previously top/bottom)
- Tab bar (previously bottom)
- Navigation controls (back, close, done)

### Placement Order (Top to Bottom)
1. Navigation actions (Back, Close)
2. Prominent actions (Done, Save)
3. Action groups
4. Remaining items
5. (Overflow for items that don't fit)

### PM/UX Decision Points
- **Prioritize which controls stay visible**: Not all will fit in the vertical
  rail. Use `ToolbarItemVisibilityPriority` to rank.
- **Preserve key actions**: Compose, New Note, Add — these should never overflow
- **Minimize text buttons**: Icons/symbols work better in vertical bars
- **Group related items**: Reduce visual clutter

### Bar Compression
When space is very tight, the system compresses either the toolbar or tab bar:
- **Navigation-focused apps** (e.g., Settings): Keep tab bar, compress toolbar
  to overflow
- **Task-focused apps** (e.g., Notes editor): Keep toolbar, minimize tab bar

---

## 5. Resources

### Apple Design Resources
- [Designing for iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios)
- [Layout Guide](https://developer.apple.com/design/human-interface-guidelines/layout)

### Apple Videos (Essential Viewing for PMs)
1. [Design for iPhone Duo](https://developer.apple.com/videos/play/tech-talks/111466) — Overview
2. [Raise the bar with iPhone Duo](https://developer.apple.com/videos/play/tech-talks/111462) — Vertical controls deep dive
3. [Strike a pose with adaptive layouts on iPhone Duo](https://developer.apple.com/videos/play/tech-talks/111463) — Layout patterns

### Key Technical APIs (For Engineering Handoff)
- `NavigationSplitView` / `UISplitViewController` — Split view
- `ArrangementView` — New Duo-specific layout
- `safeAreaInsets` — Safe area handling
- `ToolbarItemVisibilityPriority` / `UIBarButtonItemVisibilityPriority` — Control prioritization
- `ToolbarOverflowMenu` / `additionalOverflowItems` — Overflow management

---

# iPhone Duo — Design System & Adaptive Token Guide

> **Audience**: UX/UI Designers · Design Systems · iOS & Cross-Platform Engineers
> **Goal**: Establish shared adaptive layout tokens, breakpoints, grid rules,
> typography limits, and component behaviors so designs translate cleanly into
> SwiftUI, UIKit, and hybrid implementations without hardcoded pixel hacks.

---

## 1. Core Principle: Design by Size Class & Window Width, Never by Device Name

Do **not** hardcode logic like `if device == .iPhoneDuo`. iPhone Duo changes
effective width dynamically across:
- Outer display (closed)
- Inner display (open flat)
- Split View multitasking (sharing inner display with another app)
- Partially folded poses (Book / Laptop)

Always drive layout decisions from **Size Classes** (`compact` vs `regular`),
**available container width**, and **dynamic `safeAreaInsets`**.

---

## 2. Adaptive Breakpoint System

Use 4 semantic layout tiers in both Figma Modes and code:

| Tier | Typical Context | Horizontal Size Class | Approx. Content Width | Recommended Pattern |
|---|---|---|---|---|
| **Tier 1: Compact** | Outer Display (Portrait) or Narrow Split View multitasking | `.compact` | `< 440pt` | Single column, Push navigation, 2-col compact grid |
| **Tier 2: Compact-Wide** | Outer Display (Landscape) or 50/50 Multitasking Split | `.compact` | `440pt – 599pt` | Single column with `max-width`, 2-col grid, compact arrangement |
| **Tier 3: Regular-Duo** | Inner Display (Open Flat — Portrait/Landscape) | `.regular` | `600pt – 899pt` | `NavigationSplitView`, `ArrangementView`, 2–4 even-column grid |
| **Tier 4: Expanded** | iPad / Wide External Canvas (shared codebase) | `.regular` | `≥ 900pt` | 3-column Split View or 4–6 column grid |

> **Important (iPad ≠ Duo Inner)**: Even though both report `.regular` width,
> iPhone Duo's inner display (~7.5") is tighter than a 10.9"+ iPad. Do not drop
> an untouched 3-column iPad layout onto Duo — prefer **2 panes** (`320pt` list +
> fluid detail) and tighter padding.

---

## 3. Adaptive Layout & Spacing Tokens

Share the same token names between Figma Variables and code (`DesignTokens`):

| Token Name | Compact (Outer) | Regular (Inner) | Rule / Rationale |
|---|---|---|---|
| `layout.margin.horizontal` | `16pt` | `20pt – 24pt` | Always applied *inside* system `safeAreaInsets` |
| `layout.gutter.grid` | `12pt` | `16pt` | Spacing between grid cards |
| `layout.gutter.fold` | `0pt` | **Dynamic (`safeAreaInsets`)** | Never hardcode hinge width; let system safe area or split divider absorb the fold |
| `layout.reading.maxWidth` | `100%` | `600pt – 680pt` (centered) | Prevents unreadable 100+ character text lines on wide inner display |
| `layout.form.maxWidth` | `100%` | `520pt – 600pt` (centered) | Keeps checkout, login, and settings forms scannable |
| `layout.split.sidebarWidth` | N/A (collapses) | `300pt – 340pt` | Balanced list pane leaving room for comfortable detail reading |
| `layout.touchTarget.min` | `44pt × 44pt` | `44pt × 44pt` | Apple HIG minimum; critical on Vertical Side Rail and near hinge |
| `layout.rail.itemGap` | `8pt` min | `8pt – 12pt` | Prevents accidental neighbor taps in vertical rail |

---

## 4. Grid & Fold-Safety Rules

1. **Even Columns Rule (Mandatory on Inner Display)**:
   - Outer display: `1` or `2` columns.
   - Inner display: **ALWAYS even column counts (`2`, `4`, `6`)** so the center
     fold falls cleanly into the center gutter instead of slicing a card in half.
2. **No Interactive Elements Crossing the Fold**:
   - Buttons, toggles, sliders, segmented controls, and video scrubbers must sit
     cleanly on one side of the fold in Book/Laptop poses.
3. **Cards & Media Scaling**:
   - Never stretch a 1:1 or 4:5 feed photo to 100% of the inner display width.
     Switch to a **2-column masonry/card layout**, or cap the single-column card
     at `layout.reading.maxWidth` (`600pt`).
   - Vertical 9:16 video should pair with a secondary pane via `ArrangementView`
     rather than displaying huge pillarbox black bars.

---

## 5. Typography & Dynamic Type

- **Optimal Line Length**: Target **50–75 characters per line** on the inner
  display (enforced via `layout.reading.maxWidth`).
- **Consistent Perceived Scale**: Do not artificially blow up body text size on
  the inner display; let the extra space show *more context* (e.g., list +
  detail), not oversized phone UI.
- **Dynamic Type Stress Check**:
  - Test every screen at **Default**, **AX1**, and **AX3**.
  - On **Outer Display** (compact width), allow horizontal rows (e.g., label +
    value + CTA) to stack vertically at Accessibility text sizes.
  - In **Split View**, ensure sidebar rows truncate cleanly (2 lines max) and
    never push the detail pane below usable reading width.

---

## 6. Ergonomics & Touch Zones

- **Outer Display (One-Handed Dominance)**:
  - Users hold the closed Duo like a compact phone for quick 3-second tasks.
  - Place primary actions within lower/middle thumb reach on the Vertical Side
    Rail and screen body; avoid burying key actions behind multi-step menus.
- **Inner Display (Two-Handed / Tabletop)**:
  - Keep controls **proximate to the pane they affect** (list actions near the
    list pane, detail actions near the detail pane — avoid making users reach
    across the hinge).
  - In **Laptop Mode (~90°)**, keep passive viewing content on the upper panel
    and all interactive controls/keyboard on the lower panel.

---

## 7. Component Adaptation Matrix

| Component | Compact (Outer) | Regular (Inner Flat) | Partially Folded (Book / Laptop) |
|---|---|---|---|
| **Tab Bar & Toolbar** | Vertical Side Rail (icons only) | Vertical Side Rail (landscape) / Adaptive | System-managed; verify priority order |
| **List → Detail** | Push navigation (`NavigationStack`) | Side-by-side (`NavigationSplitView`) + Detail Placeholder | Split aligns naturally along center fold |
| **Data Grid / Gallery** | 2 columns | 4 columns (even) | Strict even columns (2 or 4); fold = gutter |
| **Long-Form Content / Forms** | Full width (`16pt` margin) | Centered `max-width: 600–680pt` | Single pane or paired with outline/summary |
| **Bottom Sheets** | Standard detents (`.medium`, `.large`) | Form sheet / popover / side panel | System repositions to avoid fold; no fixed pixel height |
| **Media + Comments / Map + List** | Overlay / Sheet | `ArrangementView` (`.split` style) | `ArrangementView` (`.overlay` style) automatically splits around fold |
| **Charts & Dashboards** | 1-col stacked metric cards | 2-col or 4-col even widget grid | Even grid; charts stay within one half (never bisected) |
| **Empty / Unselected State** | N/A (list is full screen) | **Required** branded Detail Placeholder (`ContentUnavailableView`) | Same placeholder on right panel |

---

## 8. Dark Mode, Contrast & Reserved Regions

- **Consistent Appearance**: Dark Mode / Light Mode state must stay identical
  across Outer ↔ Inner transitions without flash or wrong surface elevation.
- **Outer Camera & Dynamic Island**: Always present on outer display; keep top
  status/Live Activity surfaces clear of custom overlays.
- **Inner Camera (Behind-Display)**: Appears *only* when active (video call,
  selfie, AR). Never place critical controls permanently in the camera activation
  zone without reacting to `safeAreaInsets` changes.

---

# iPhone Duo — Vertical Side Rail & Iconography Audit Kit

> **Audience**: UX/UI Designers · Product Managers · iOS Engineers
> **Why This Matters**: Moving tab bars and toolbars from the bottom/top into a
> **Vertical Side Rail** is the #1 most visible change on iPhone Duo — affecting
> almost every screen of every app, even when the device is closed.

---

## 1. Anatomy of the Vertical Side Rail

On iPhone Duo, system navigation controls, tab bar items, and toolbar actions
stack vertically along the edge of the screen.

```text
┌───┬──────────────────────────┐
│ ← │  1. Navigation (Back/X)  │  ← Always top
├───┤                          │
│ ✓ │  2. Prominent Action     │  ← Done / Save / Compose (required)
├───┤                          │
│ 🏠│                          │
│ 🔍│  3. Tab / Action Groups  │  ← High-priority core destinations
│ 💬│                          │
│ 👤│                          │
├───┤                          │
│ ⋯ │  4. System Overflow Menu │  ← Optional / secondary actions
└───┴──────────────────────────┘
```

### Placement Order (Top → Bottom)
1. **Navigation actions**: Back, Close, Dismiss
2. **Prominent / Primary actions**: Compose, Save, Done, Add
3. **Action groups & Core tabs**: Logically grouped destinations or editing tools
4. **Remaining items**: Secondary actions
5. **Overflow (`⋯`)**: System-managed menu for items that cannot fit vertically

---

## 2. Bottom Tab Bar → Icon-Only Rail Migration

Text labels under tab icons truncate or disappear in the vertical rail. Every
tab icon must stand on its own.

### The 5-Second Icon Comprehension Test
Before locking designs, test every tab/toolbar icon **with its text label removed**:
1. Show the naked icon to 3 teammates (or users) outside your squad.
2. Ask: *"What happens if you tap this?"*
3. If fewer than 2/3 answer correctly within 5 seconds → **the icon fails**.
   Replace it with a clearer SF Symbol or rethink the metaphor.

### Iconography Rules
- **Prefer SF Symbols** (consistent optical weight, automatic Dynamic Type &
  accessibility scaling, built-in RTL mirroring).
- **Clear Active vs. Inactive States**: Use outlined (`house`) for inactive and
  filled (`house.fill`) + tint highlight for active.
- **Tab Count Discipline**:
  - **Ideal**: `3 – 4` top-level tabs (fits cleanly on both Outer and Inner).
  - **5+ tabs**: Expect items 5+ to overflow into `⋯` on compact heights. Either
    consolidate tabs or rank the least-used tab lowest.
- **Badges & Unread Dots**:
  - Keep numeric badges compact (`99+` max) anchored top-trailing on the icon.
  - Never rely on badge width expanding the rail.
- **Accessibility Mandatory**: Even when text is hidden visually, **every** rail
  item MUST have a clear `accessibilityLabel` (and `accessibilityValue` for
  badge counts, e.g., `"Inbox, 4 unread"`).

### Quick SF Symbol Audit Table (Fill Per App)
| Current Tab / Action | Current Label | Icon Only Clear? | Recommended SF Symbol | Priority |
|---|---|---|---|---|
| `[e.g., Home]` | `"Home"` | ✅ Yes | `house` / `house.fill` | `.high` |
| `[e.g., Discover]` | `"Explore"` | ⚠️ Ambiguous | `safari` or `magnifyingglass` | `.high` |
| `[e.g., Deals]` | `"Flash Sale"` | ❌ Needs text | `tag` / `bolt.fill` | `.standard` / `.automatic` |
| `[e.g., More]` | `"Settings"` | ✅ Yes | `gearshape` | `.low` |

---

## 3. Toolbar Visibility Priority Matrix

Explicitly classify every screen's toolbar actions so the system never hides a
critical button into `⋯` while keeping a low-value icon visible.

| Priority Tier | SwiftUI (`ToolbarItemVisibilityPriority`) / UIKit (`UIBarButtonItemVisibilityPriority`) | When to Use | Examples |
|---|---|---|---|
| **Tier 1: `.high`** | `.visibilityPriority(.high)` / `.high` | Core job of the screen; stays visible longest | Compose, Send, Save, Done, Share (media), Add to Cart |
| **Tier 2: `.automatic` / `.standard`** | `.visibilityPriority(.automatic)` / `.standard` | Frequently used contextual tools (system default) | Search, Filter, Bookmark, Camera |
| **Tier 3: `.low`** | `.visibilityPriority(.low)` / `.low` | Power-user or infrequent actions (overflows to `⋯` first) | Sort options, Export, Print, Report, Help |

*(Need finer ordering within a tier? Use `init(higherThan:)` / `init(lowerThan:)` on `ToolbarItemVisibilityPriority` or `UIBarButtonItemVisibilityPriority`.)*

**Audit Rule**: Never mark more than **2–3 toolbar items** as `.high` on a
single screen; otherwise the rail crowds out tabs or forces awkward compression.

---

## 4. Bar Compression Decision Tree

When vertical height is tight (e.g., Closed Landscape or compact height), iOS
compresses either the **Tab Bar** or the **Toolbar**:

- **Is this screen Navigation-focused?** *(e.g., Home, Feed, Browse, Settings)*
  - **Keep Tab Bar visible**, allow Toolbar actions to collapse into Overflow `⋯`.
- **Is this screen Task-focused?** *(e.g., Note Editor, Photo Editor, Composer, Checkout)*
  - **Keep Toolbar visible**, allow Tab Bar to minimize/collapse.

Document this choice explicitly in Section 2.2 of your
[Screen Transformation Spec](./screen-spec-template.md).

---

## 5. Resolving Common UI Collisions

### 5.1 Floating Action Buttons (FABs)
- **Risk**: Bottom-leading or bottom-trailing FABs collide with the Vertical Side
  Rail or cover content on compact outer displays.
- **Fix**:
  1. **Preferred**: Promote the FAB action into the Vertical Side Rail as a
     `.high` priority primary toolbar item (e.g., Compose `square.and.pencil`).
  2. **If FAB must remain**: Anchor relative to `safeAreaLayoutGuide` (never raw
     screen edges) on the **opposite side** of the rail, with `≥ 16pt` inset.

### 5.2 Sticky Bottom CTAs (E-Commerce, Booking, Payments)
- **Example**: Fixed `"Add to Cart — $49"` bar pinned to the bottom of Product Detail.
- **Fix**:
  - On **Outer Display**: Respect horizontal safe area so the CTA bar starts
    *beside* the Vertical Side Rail, never underneath it.
  - On **Inner Display (Split View)**: Pin the CTA inside the **Detail Pane**
    (right half), never spanning full width across the fold line.

### 5.3 Custom Bottom Tab Bars & Custom Navigation Bars
- **Risk**: Custom `UIView` bottom bars do **not** automatically move to the
  Vertical Side Rail, causing double-chrome (system rail + custom bottom bar)
  or clipped touch targets.
- **Fix**:
  - **Phase A (Minimum)**: Respect `safeAreaInsets` so custom bars never overlap
    the system rail or fold.
  - **Phase B (Target)**: Migrate to native `TabView` / `UITabBarController` and
    standard navigation/toolbar APIs to get automatic Duo ergonomics for free.

### 5.4 Mini-Players & Floating Banners (Audio, Call, Cart Toast)
- Anchor floating bars inside the content safe area, cap width at `≤ 520pt` on
  the inner display (or dock inside the active Split View pane), and ensure they
  never straddle the center fold.

---

# iPhone Duo — Figma Architecture & Design-to-Dev Handoff Playbook

> **Audience**: UX/UI Designers · Design Systems · Frontend/iOS Engineers
> **Goal**: Structure Figma files, Variables, Auto Layout frames, and Handoff
> annotations so engineers can implement iPhone Duo layouts directly without
> ambiguity or back-and-forth guessing.

---

## 1. Recommended Figma File Structure

Organize Duo redesign work into predictable pages so PMs, Designers, Devs, and
QA always know where to look:

```text
📁 [App Name] — iPhone Duo Redesign
├── 📄 00_Overview & Status         — Links to PRD, Screen Specs, Phase A/B/C tracker
├── 📄 01_Duo_Foundation_Kit        — Device frames, Fold Zone overlays, Vertical Rail kits
├── 📄 02_Components_Adaptive       — Split View, Arrangement View, Even Grids, Empty States
├── 📄 03_Phase_A_Launch_Ready      — Breaking fixes, Vertical Rail, Outer/Inner core screens
├── 📄 04_Phase_B_Split_Enhance     — Master-Detail Split Views, Multi-column feeds
├── 📄 05_Phase_C_Pose_Delight      — Book, Laptop (~90°), Tent mode explorations
└── 📄 99_Archive_Before_States     — Original iPhone screens for Before → After reference
```

---

## 2. Setting Up Figma Variables & Modes

Create a dedicated Variable Collection named **`Duo Layout`** with 4 Modes so
designers can test responsive adaptation by switching Modes instead of redrawing
every screen from scratch:

| Variable | `Outer-Compact` | `Inner-Flat` | `Inner-Book` | `Inner-Laptop` |
|---|---|---|---|---|
| `margin/horizontal` | `16` | `24` | `20` | `20` |
| `gutter/grid` | `12` | `16` | `16` | `16` |
| `gutter/fold` | `0` | `0` | `32` *(guide only)* | `32` *(guide only)* |
| `grid/columns` | `2` | `4` | `4` *(even)* | `2` |
| `content/maxWidth` | `440` | `640` | `640` | `640` |
| `split/sidebarWidth` | `0` *(hidden)* | `320` | `320` | `0` |

> **Reminder for Dev Handoff**: `gutter/fold` in Figma is a **visual design
> guide** to prevent placing elements across the hinge. In code, engineers MUST
> read dynamic `safeAreaInsets`, never hardcode `32pt`.

---

## 3. Auto Layout Rules for Duo-Ready Frames

Before marking a frame **Ready for Dev**, verify every layer follows fluid rules:

1. **Use `Fill container` / `Hug contents`**, not fixed pixel widths on cards,
   text blocks, buttons, or list rows.
2. **Apply `Min width` and `Max width`** directly in Figma Auto Layout:
   - Single-column reading / form containers → `Max width: 600–640` (centered).
   - Split View sidebar → `Min width: 280`, `Max width: 340`.
   - Grid cards → `Fill container` inside an even-column Auto Layout row.
3. **Add a Toggleable Overlay Component (`_Duo_Guides`)** on top of every frame
   (locked, non-exportable or separate layer):
   - Vertical Side Rail safe zone
   - Center Fold exclusion band (vertical for Book, horizontal for Laptop)
   - Dynamic Island (Outer) / Behind-Display Camera activation zone (Inner)
4. **Always Design the Unselected / Empty Detail State**:
   - Every `NavigationSplitView` screen MUST include a frame showing what renders
     in the Detail Pane when nothing is selected yet (or specify auto-selecting
     the first item).

---

## 4. Mandatory Handoff Annotation Kit

Attach standardized callout badges next to each screen in Dev Mode so engineers
never have to guess intent:

| Badge | Example Annotation | What Dev Implements |
|---|---|---|
| `[RAIL]` | `[RAIL: Compose = .high, Filter = .low]` | `.visibilityPriority(.high / .low)` / `UIBarButtonItem.visibilityPriority` |
| `[COMPRESS]` | `[COMPRESS: Task-focused — keep toolbar]` | Bar compression behavior on compact heights |
| `[LAYOUT]` | `[LAYOUT: NavigationSplitView (320pt / fluid)]` | Native container selection |
| `[GRID]` | `[GRID: Even cols — 2 Outer / 4 Inner]` | Adaptive even-column calculation |
| `[FOLD]` | `[FOLD: Split around hinge, no CTA across center]` | Safe area + pane anchoring |
| `[MAX-W]` | `[MAX-W: 640pt centered on Inner]` | `.frame(maxWidth: 640)` centered |
| `[STATE]` | `[STATE: Persist scroll + draft text + active tab]` | State restoration contract |
| `[MOTION]` | `[MOTION: Crossfade; snap if Reduced Motion]` | Transition animation + a11y fallback |

---

## 5. Minimum Frame Matrix per Feature (Don't Over-Design!)

You do **not** need 15 frames for every screen. Ship this pragmatic set:

| Phase | Required Frames per Screen | Optional (Only if Screen Uses Pose UX) |
|---|---|---|
| **Phase A** | 1. Outer Portrait (`Compact`)<br>2. Inner Flat Portrait (`Regular`)<br>3. Vertical Rail Priority & Overflow `⋯` state | Outer Landscape |
| **Phase B** | Above +<br>4. Inner Split View / Arrangement View (with Detail selected + Empty placeholder) | Multitasking 50/50 split |
| **Phase C** | Above + | 5. Book Mode (~120°)<br>6. Laptop Mode (~90°)<br>7. Tent Mode (if media/presentation) |

---

## 6. Exporting Frames for AI Audits & Triad Reviews

When exporting Figma frames to feed into this skill (e.g., `design-pack.md` or
`triad-kickoff-pack.md`):
- **Format**: `PNG` at `2x` resolution (crisp enough to inspect icons & text).
- **Naming Convention**: `<Order>_<ScreenName>_<Display>_<Orientation>.png`
  - Example: `01_HomeFeed_Outer_Portrait.png`, `01_HomeFeed_Inner_Flat.png`
- **Include Key States**: Export at least 1 frame with the keyboard open or a
  modal/bottom sheet active if the screen relies heavily on input or overlays.
- **Figma MCP Tip**: If your team connects Figma via MCP, keep layer names
  semantic (`VerticalSideRail`, `MasterListPane`, `DetailPane`, `StickyCTA`) so
  AI tools map Figma nodes accurately to SwiftUI/UIKit components.

---

# iPhone Duo Visual Patterns: Before → After

Reference diagrams showing how common UI patterns transform on iPhone Duo.
Use these to communicate layout changes to stakeholders, designers, and
engineers.

---

## Pattern 1: Bottom Tab Bar → Vertical Side Rail

The most universal change. Affects virtually every app.

### Before (Standard iPhone)
```
┌─────────────────────────────┐
│  ← Title              ⋯    │  ← Navigation Bar (top)
│─────────────────────────────│
│                             │
│                             │
│        Content Area         │
│                             │
│                             │
│                             │
│─────────────────────────────│
│  🏠    🔍    ➕    🔔    👤  │  ← Tab Bar (bottom)
└─────────────────────────────┘
```

### After (iPhone Duo — Outer Display)
```
┌───┬──────────────────────┐
│ ← │                      │
│───│                      │
│ 🏠│                      │
│ 🔍│     Content Area     │
│ ➕│                      │
│ 🔔│                      │
│ 👤│                      │
│   │                      │
└───┴──────────────────────┘
  ↑
  Vertical Side Rail
  (icons only, no text)
```

### Key Change
- Tab bar items move from horizontal bottom strip to vertical side rail
- Text labels drop off — **icons must be self-explanatory**
- Items ordered top-to-bottom by priority
- 5+ items may overflow into a system "⋯" menu

---

## Pattern 2: Push Navigation → Split View

Applies to any app with list → detail flow (Mail, Chat, Settings, E-Commerce).

### Before (Standard iPhone)
```
Screen 1 (List)              Screen 2 (Detail)
┌─────────────────┐          ┌─────────────────┐
│  ← Inbox        │  tap →   │  ← Back         │
│─────────────────│          │─────────────────│
│ ● John    2m    │ ──────►  │ From: John      │
│   Sarah   5m    │          │ Subject: Hey    │
│   Mike    1h    │          │                 │
│   Team    3h    │          │ Hi, are you     │
│                 │          │ free tomorrow?  │
└─────────────────┘          └─────────────────┘
  (user must tap               (user must tap
   "Back" to return)            to see list)
```

### After (iPhone Duo — Inner Display, Split View)
```
┌───┬─────────────────┬──────────────────────┐
│ ← │ Inbox           │ From: John           │
│───│─────────────────│──────────────────────│
│ 📥│ ● John    2m    │ Subject: Hey         │
│ 📤│   Sarah   5m    │                      │
│ 🗑│   Mike    1h    │ Hi, are you          │
│ ⋯│   Team    3h    │ free tomorrow?       │
│   │                 │                      │
│   │                 │ [Reply] [Forward]    │
└───┴─────────────────┴──────────────────────┘
       List Pane             Detail Pane
       (always visible)      (updates on tap)
```

### Key Change
- Both list and detail visible simultaneously
- No "back" button needed — tap another list item to switch
- Side rail holds navigation + toolbar items
- On closing device → collapses back to single-pane push navigation

---

## Pattern 3: Full-Width Feed → Multi-Column Layout

Applies to social media, news, and content discovery apps.

### Before (Standard iPhone)
```
┌─────────────────────────────┐
│ ┌─────────────────────────┐ │
│ │ 👤 User Name    · 2h    │ │
│ │ ┌─────────────────────┐ │ │
│ │ │                     │ │ │
│ │ │   Full-width image  │ │ │  ← Image stretches
│ │ │   (takes entire     │ │ │     100% of screen
│ │ │    screen width)    │ │ │
│ │ │                     │ │ │
│ │ └─────────────────────┘ │ │
│ │ ❤️ 234  💬 45  ↗️ 12    │ │
│ │ Long caption text that  │ │
│ │ wraps at screen edge... │ │
│ └─────────────────────────┘ │
│ ┌─────────────────────────┐ │
│ │ 👤 Another Post         │ │
│ │ ...                     │ │
└─────────────────────────────┘
```

### After (iPhone Duo — Inner Display, 2-Column)
```
┌───┬───────────────────────────────────────┐
│ 🏠│ ┌────────────────┐ ┌────────────────┐ │
│ 🎬│ │ 👤 User  · 2h  │ │ 👤 User2 · 5h │ │
│ 👥│ │ ┌────────────┐ │ │ ┌────────────┐ │ │
│ 🔔│ │ │  Image     │ │ │ │  Image     │ │ │
│ ☰│ │ │  (half     │ │ │ │  (half     │ │ │
│   │ │ │   width)   │ │ │ │   width)   │ │ │
│   │ │ └────────────┘ │ │ └────────────┘ │ │
│   │ │ ❤️ 234 💬 45   │ │ ❤️ 89 💬 12   │ │
│   │ │ Caption text   │ │ Caption text   │ │
│   │ └────────────────┘ └────────────────┘ │
│   │ ┌────────────────┐ ┌────────────────┐ │
│   │ │ Next post...   │ │ Next post...   │ │
└───┴───────────────────────────────────────┘
```

### Key Change
- Feed switches from 1-column to 2-column card layout
- Images are constrained to card width (not full screen)
- Text wraps within card boundaries — much more readable
- Users see 2× more content per viewport
- **Fallback**: If 2-column is too complex, at minimum set `max-width: 600pt` and center the single column

---

## Pattern 4: Vertical Video (9:16) → Arrangement View

Applies to Reels, Shorts, TikTok, and any vertical video player.

### Before (Standard iPhone — Full Screen)
```
┌─────────────────────────────┐
│                             │
│                             │
│     9:16 Vertical Video     │
│     fills entire screen     │
│                             │
│                    ❤️ 21K   │  ← Buttons overlay
│                    💬 7K    │     on top of video
│                    ↗️ 12    │
│                    💬 Send  │
│                             │
│ @creator · Description...   │
│ 🎵 Original Sound           │
└─────────────────────────────┘
```

### After (iPhone Duo — Inner Display, Arrangement View)
```
┌───┬──────────────────┬─────────────────────┐
│ 🏠│                  │  Comments           │
│ 🎬│                  │  ───────────────    │
│ 👥│  9:16 Video      │  @user1: Amazing!  │
│ 🔔│  (native size,   │  @user2: 🔥🔥🔥    │
│ 👤│   NO overlays)   │  @user3: Tutorial? │
│   │                  │  ───────────────    │
│   │                  │  ❤️ 21K  ↗️ 12     │
│   │                  │  ───────────────    │
│   │                  │  Related Reels:    │
│   │                  │  [thumb] [thumb]   │
│   │  @creator        │  [thumb] [thumb]   │
└───┴──────────────────┴─────────────────────┘
       Video Pane           Interaction Pane
       (clean, no UI)       (comments, actions)
```

### Key Change
- Video plays at native 9:16 ratio without pillarbox black bars
- All interaction UI (likes, comments, share) moves to a dedicated right pane
- Users can read/write comments without the UI covering the video
- On closing device → returns to standard full-screen overlay mode

---

## Pattern 5: Laptop Mode (Partially Folded ~90°)

Applies to productivity, messaging, and content creation apps.

### Laptop Mode Layout
```
┌──────────────────────────────────────┐
│                                      │
│          CONTENT DISPLAY             │
│    (document, chat thread, video,    │
│     or camera viewfinder)            │
│                                      │
│                                      │
├════════════════ FOLD ════════════════┤
│                                      │
│          CONTROLS / INPUT            │
│    (keyboard, toolbar, media         │
│     picker, or game controls)        │
│                                      │
└──────────────────────────────────────┘
```

### Use Cases by App Type
| App Type | Top Half (Display) | Bottom Half (Controls) |
|----------|-------------------|----------------------|
| **Messaging** | Chat thread (scrollable) | Keyboard + emoji picker + attachment bar |
| **Camera** | Viewfinder preview | Shutter button + mode selector + gallery |
| **Video Call** | Remote participant video | Self-view + mute/camera/hang-up controls |
| **Document Editor** | Document preview/reading | Formatting toolbar + keyboard |
| **Music** | Album art + lyrics | Playback controls + queue |

---

## Pattern 6: Tent Mode (Standing on Edges)

Applies to video, presentation, and shared-viewing apps.

### Tent Mode Layout
```
         ┌─────────────────┐
        ╱                   ╲
       ╱   OUTER DISPLAY     ╲
      ╱    (facing viewer)    ╲
     ╱                         ╲
    ╱   Shows: video playback,  ╲
   ╱    presentation slides,     ╲
  ╱     photo slideshow,          ╲
 ╱      or event info/QR code     ╲
╱                                   ╲
─────────── table surface ───────────

Inner display faces DOWN (off / controls only)
```

### Use Cases
| Scenario | Outer Display Shows | Inner Display |
|----------|--------------------|-----------------------|
| **Cooking** | Recipe video playing | Off (saves battery) |
| **Presentation** | Slides for audience | Speaker notes (private) |
| **Gathering** | Event QR code / schedule | Admin controls |
| **Music** | Album art + now playing | Queue management |

---

## Pattern 7: Fold-Aware Grid (Even Columns)

Applies to any app with grid/collection views (photos, products, settings).

### Before (Odd Columns — BROKEN)
```
┌──────────────────────────────────────────┐
│  ┌──────┐  ┌──────┐  ┌──────┐           │
│  │ Item │  │ Item │  │ Item │  ← 3 cols │
│  └──────┘  └──────┘  └──────┘           │
│  ┌──────┐  ┌───╫──┐  ┌──────┐           │
│  │ Item │  │ It╫  │  │ Item │           │
│  └──────┘  └───╫──┘  └──────┘           │
│                ╫                         │
│           FOLD LINE                      │
│    (bisects middle column! 🔴)           │
└──────────────────────────────────────────┘
```

### After (Even Columns — CORRECT)
```
┌──────────────────────────────────────────┐
│  ┌──────┐  ┌──────┐ ║ ┌──────┐ ┌──────┐ │
│  │ Item │  │ Item │ ║ │ Item │ │ Item │ │
│  └──────┘  └──────┘ ║ └──────┘ └──────┘ │
│  ┌──────┐  ┌──────┐ ║ ┌──────┐ ┌──────┐ │
│  │ Item │  │ Item │ ║ │ Item │ │ Item │ │
│  └──────┘  └──────┘ ║ └──────┘ └──────┘ │
│                      ║                    │
│                 FOLD LINE                 │
│    (acts as natural divider ✅)           │
└──────────────────────────────────────────┘
```

### Rule
> **Always use EVEN column counts (2, 4, 6) on the inner display when the
> device is partially folded.** The fold acts as a natural gutter between
> the two halves.

---

## Quick Reference: Which Pattern Applies?

| If your app has... | Apply Pattern |
|--------------------|---------------|
| Bottom tab bar | Pattern 1 (Vertical Rail) |
| List → Detail navigation | Pattern 2 (Split View) |
| Content feed (social, news) | Pattern 3 (Multi-Column) |
| Vertical video (Reels/Shorts) | Pattern 4 (Arrangement View) |
| Text input / content creation | Pattern 5 (Laptop Mode) |
| Hands-free viewing scenarios | Pattern 6 (Tent Mode) |
| Photo/product grids | Pattern 7 (Even Columns) |

---

# App Category Guide: iPhone Duo Conversion Profiles

Pre-built audit profiles organized by app vertical. Use this guide to quickly
identify the most impactful Duo conversion areas for a specific type of app,
rather than scanning a generic checklist.

---

## How to Use This Guide

1. Identify your app's primary category from the list below
2. Read the "Top Duo Concerns" — these are the areas most likely to have 🔴
   Breaking issues for this category
3. Review the "Primary Wow Factor" — this is the single biggest UX opportunity
   on Duo for this category
4. Use the "Audit Focus" checklist to prioritize which PM Checklist items to
   evaluate first

---

## 1. Social Media / Feed Apps
*Examples: Facebook, X (Twitter), Instagram, Threads, LinkedIn*

### Top 3 Duo Concerns
| # | Concern | Why It Breaks |
|---|---------|---------------|
| 1 | **Feed posts stretch to full width** | On the wide inner display, a single-column feed with full-width images becomes comically oversized. Text lines become unreadably long. |
| 2 | **Vertical video (Reels/Shorts) gets pillarboxed** | 9:16 content on a near-square inner display creates huge black bars on both sides. |
| 3 | **Tab bar text truncation** | Social apps often have 5+ tabs with text labels (Home, Search, Reels, Shop, Profile). All will truncate in the vertical side rail. |

### Primary Wow Factor
**2-Column Masonry Feed + Arrangement View for Video**
- Feed: Switch from single-column to 2-column card layout (like Pinterest/iPad) on the inner display. Users see 2× more content per scroll.
- Video: Use Arrangement View to show video on one side and comments/reactions on the other. No more UI overlaying the creator's content.

### Audit Focus (Priority Order)
1. ☐ Measure post/card max-width behavior on wide screens
2. ☐ Identify all vertical video (9:16) playback surfaces
3. ☐ Count tab bar items and check for text labels
4. ☐ Check Stories tray horizontal scroll behavior
5. ☐ Evaluate comment/reply sheet behavior on wide display

### Duo Layout Recommendation
```
┌─────────────────────────────────────────────┐
│  INNER DISPLAY (Open)                       │
│                                             │
│  ┌─────────────┐  ┌─────────────┐           │
│  │  Post Card  │  │  Post Card  │  ← 2-col  │
│  │  (image +   │  │  (image +   │    feed   │
│  │   text)     │  │   text)     │           │
│  ├─────────────┤  ├─────────────┤           │
│  │  Post Card  │  │  Post Card  │           │
│  └─────────────┘  └─────────────┘           │
└─────────────────────────────────────────────┘

┌──────────────────────────────────────────────┐
│  REELS MODE (Arrangement View)               │
│                                              │
│  ┌──────────────────┐ ┌───────────────────┐  │
│  │                  │ │  Comments          │  │
│  │   9:16 Video     │ │  ─────────────    │  │
│  │   (native size)  │ │  Like · Reply     │  │
│  │                  │ │  ─────────────    │  │
│  │                  │ │  Related Reels    │  │
│  └──────────────────┘ └───────────────────┘  │
└──────────────────────────────────────────────┘
```

---

## 2. Messaging / Chat Apps
*Examples: WhatsApp, Telegram, Signal, iMessage, Slack, Discord*

### Top 3 Duo Concerns
| # | Concern | Why It Breaks |
|---|---------|---------------|
| 1 | **Chat bubbles stretch too wide** | On the inner display, chat bubbles without max-width become hard to read (line lengths exceed comfortable reading width of ~60-75 characters). |
| 2 | **Push navigation loses context** | Current flow: tap chat → full screen thread → tap back → return to list. On Duo, this wastes half the screen. |
| 3 | **Keyboard + fold interaction** | In laptop mode, the fold sits between the chat thread and keyboard. Input bar positioning must respect the fold region. |

### Primary Wow Factor
**Split View: Chat List + Active Thread**
The #1 most natural Split View candidate. Left pane shows conversation list, right pane shows the active thread. Users can switch between chats without ever navigating "back." This is the killer use case for foldable messaging.

### Audit Focus (Priority Order)
1. ☐ Check if app uses `NavigationSplitView` / `UISplitViewController`
2. ☐ Measure chat bubble max-width constraints
3. ☐ Test keyboard behavior with custom input bars
4. ☐ Evaluate group chat / channel list hierarchy depth
5. ☐ Check media message (photo/video/voice) layout on wide display

### Duo Layout Recommendation
```
┌──────────────────────────────────────────────┐
│  INNER DISPLAY (Split View)                  │
│                                              │
│  ┌──────────────┐ ┌──────────────────────┐   │
│  │ Chat List    │ │ Active Thread        │   │
│  │              │ │                      │   │
│  │ ● John  2m  │ │  Hey, are you free?  │   │
│  │ ► Sarah 5m  │ │         Sure! 👍     │   │
│  │   Mike  1h  │ │  Great, see you at   │   │
│  │   Team  3h  │ │  the cafe at 3pm     │   │
│  │              │ │                      │   │
│  │              │ │ [Message input bar]  │   │
│  └──────────────┘ └──────────────────────┘   │
└──────────────────────────────────────────────┘
```

---

## 3. Productivity / Document Apps
*Examples: Notes, Google Docs, Notion, Todoist, Things 3*

### Top 3 Duo Concerns
| # | Concern | Why It Breaks |
|---|---------|---------------|
| 1 | **No sidebar on compact width** | Many productivity apps hide the sidebar/file browser behind a hamburger menu. This is a missed opportunity on the inner display. |
| 2 | **Editor toolbar overflow** | Rich text editors often have 10+ toolbar items (Bold, Italic, List, Image, etc.). These will aggressively overflow in the vertical rail. |
| 3 | **Form/input state loss on resize** | Opening/closing the device while editing a form or document must not lose unsaved input. |

### Primary Wow Factor
**Laptop Mode: Document Preview + Full Keyboard**
When the device is partially folded at ~90°, the top half shows the document in reading/preview mode, and the bottom half becomes a full-width typing surface with rich formatting toolbar. This mimics a real laptop experience for content creation.

### Audit Focus (Priority Order)
1. ☐ Check sidebar/drawer pattern (hamburger vs persistent)
2. ☐ Count editor toolbar items and identify priority actions
3. ☐ Test state restoration for in-progress edits
4. ☐ Evaluate document/note list → editor navigation pattern
5. ☐ Check if app supports iPad multitasking (strong indicator of Duo readiness)

### Duo Layout Recommendation
```
┌──────────────────────────────────────────────┐
│  LAPTOP MODE (Partially Folded ~90°)         │
│                                              │
│  ┌──────────────────────────────────────┐    │
│  │  Document Preview                    │    │
│  │  ─────────────────────────────       │    │
│  │  Your text appears here in a         │    │
│  │  beautiful reading layout...         │    │
│  ├──────────── FOLD ────────────────┤    │
│  │  [B] [I] [U] [Link] [List] [📎]     │    │
│  │  ┌──────────────────────────────┐    │    │
│  │  │  Full-width keyboard area    │    │    │
│  │  └──────────────────────────────┘    │    │
│  └──────────────────────────────────────┘    │
└──────────────────────────────────────────────┘
```

---

## 4. E-Commerce / Shopping Apps
*Examples: Amazon, Shopee, Lazada, Zalora, Temu*

### Top 3 Duo Concerns
| # | Concern | Why It Breaks |
|---|---------|---------------|
| 1 | **Product grid odd columns** | Most e-commerce apps use 2-column grids. On the wider inner display, they may jump to 3 columns — which gets bisected by the fold when partially open. |
| 2 | **Product detail page wastes space** | Product images that stack vertically above description text will leave huge gaps on the wide inner display. |
| 3 | **Checkout flow on wide display** | Forms and payment flows designed for narrow screens may look awkward when stretched. |

### Primary Wow Factor
**Product Image + Details Side-by-Side**
On the inner display, show the product image gallery on the left and the product details (price, reviews, Add to Cart) on the right. Users can swipe through photos while reading reviews simultaneously — no more scrolling up and down.

### Audit Focus (Priority Order)
1. ☐ Check product grid column count behavior on wide screens
2. ☐ Evaluate product detail page layout (stacked vs. side-by-side)
3. ☐ Test checkout form on wide display (max-width, centering)
4. ☐ Check image carousel/gallery behavior
5. ☐ Evaluate search results page grid layout

### Duo Layout Recommendation
```
┌──────────────────────────────────────────────┐
│  PRODUCT DETAIL (Split View)                 │
│                                              │
│  ┌──────────────────┐ ┌──────────────────┐   │
│  │                  │ │ Product Name     │   │
│  │   [Product       │ │ ⭐⭐⭐⭐½ (2.3k)  │   │
│  │    Image         │ │                  │   │
│  │    Gallery]      │ │ $49.99  $79.99   │   │
│  │                  │ │                  │   │
│  │  ● ● ● ○ ○      │ │ [Add to Cart]    │   │
│  │                  │ │ [Buy Now]        │   │
│  └──────────────────┘ └──────────────────┘   │
└──────────────────────────────────────────────┘
```

---

## 5. Video / Streaming Apps
*Examples: YouTube, Netflix, TikTok, Disney+, Twitch*

### Top 3 Duo Concerns
| # | Concern | Why It Breaks |
|---|---------|---------------|
| 1 | **Aspect ratio mismatch** | 16:9 landscape videos get letterboxed vertically. 9:16 vertical videos get pillarboxed horizontally. Neither fills the inner display well. |
| 2 | **Full-screen player assumptions** | Many video players assume they own the entire screen. On Duo, they need to coexist with other UI. |
| 3 | **Player controls overlap fold** | Play/pause, scrubber, and volume controls centered at the bottom may land on the fold region when partially open. |

### Primary Wow Factor
**Tent Mode: Hands-Free Viewing**
Place the device in tent mode on a table. The outer display plays the video while the inner display shows playback controls or is turned off to save battery. Perfect for watching while cooking, eating, or working out.

### Audit Focus (Priority Order)
1. ☐ Check all video aspect ratios supported (16:9, 9:16, 1:1, 4:3)
2. ☐ Test player controls in partially folded state
3. ☐ Evaluate PiP (Picture-in-Picture) support
4. ☐ Check if video + metadata (comments, description) can split
5. ☐ Test background audio/video behavior on fold

---

## 6. Maps / Navigation Apps
*Examples: Google Maps, Apple Maps, Waze, Grab, Uber*

### Top 3 Duo Concerns
| # | Concern | Why It Breaks |
|---|---------|---------------|
| 1 | **Map renders at wrong density** | Map tiles rendered for a phone-size viewport may appear too zoomed-in on the wider inner display. |
| 2 | **Bottom sheet overlap with fold** | Map apps heavily rely on bottom sheets for place details. These may interact poorly with the fold region. |
| 3 | **Turn-by-turn navigation on fold** | Navigation mode typically uses the full screen. The fold could bisect the map or directions. |

### Primary Wow Factor
**Map + List/Details Split View**
Left side: Full interactive map. Right side: Search results list, place details, or turn-by-turn directions. Users can browse the list while seeing all pins on the map simultaneously.

### Audit Focus (Priority Order)
1. ☐ Check MapKit / Google Maps SDK viewport behavior on wide screens
2. ☐ Evaluate bottom sheet heights and fold interaction
3. ☐ Test search results overlay on wider display
4. ☐ Check turn-by-turn navigation in all poses
5. ☐ Evaluate ride-sharing pickup/dropoff UI on wide display

---

## 7. Health / Fitness Apps
*Examples: Apple Health, Strava, MyFitnessPal, Nike Run Club*

### Top 3 Duo Concerns
| # | Concern | Why It Breaks |
|---|---------|---------------|
| 1 | **Dashboard widget grid** | Health apps use dense grids of metric cards. Odd column counts will be bisected by the fold. |
| 2 | **Chart readability** | Charts designed for compact width may become overly stretched on the inner display. |
| 3 | **Active workout mode** | During exercise, users may prefer the outer display for glanceable metrics. State must sync. |

### Primary Wow Factor
**Workout Split: Live Metrics + Route Map**
During an active workout, show real-time stats (pace, heart rate, distance) on one side and the live route map on the other. No more tapping between screens while running.

---

## 8. Finance / Banking Apps
*Examples: Banking apps, PayPal, Robinhood, Wise*

### Top 3 Duo Concerns
| # | Concern | Why It Breaks |
|---|---------|---------------|
| 1 | **Biometric auth on fold/unfold** | Apps that require Face ID on every screen transition may trigger unnecessary re-authentication when opening/closing the device. |
| 2 | **Sensitive data on wide display** | Account balances and transaction details stretched across the full inner display are more visible to people nearby. |
| 3 | **Transaction list → detail pattern** | This is a classic master-detail but banking apps rarely implement Split View due to security concerns. |

### Primary Wow Factor
**Account Overview + Transaction Detail Split**
Left: Account summary with balances. Right: Transaction detail or spending analytics chart. Secure by design — both panes require the same auth level.

---

## Quick Reference Matrix

| Category | #1 Breaking Risk | #1 Wow Factor | Effort |
|----------|-----------------|---------------|--------|
| Social/Feed | Feed post width | 2-column Masonry | Large |
| Messaging | Chat bubble width | Chat List + Thread Split | Medium |
| Productivity | Toolbar overflow | Laptop Mode Compose | Medium |
| E-Commerce | Grid odd columns | Product Image + Details | Medium |
| Video/Streaming | Aspect ratio | Tent Mode Viewing | Large |
| Maps | Bottom sheet + fold | Map + List Split | Medium |
| Health/Fitness | Dashboard grid | Workout Stats + Map | Medium |
| Finance | Biometric re-auth | Account + Transactions | Small |

---

# iPhone Duo — Unified Screen Transformation Spec (Prod × Design × Dev × QA)

> **Purpose**: Single Source of Truth for converting **one screen or user flow**
> to iPhone Duo. Designed for teams actively designing and coding so Product,
> Design, Engineering, and QA stay aligned in one document before and during
> implementation.

---

## How to Use This Spec

1. **Create one spec per key screen or flow** (e.g., `HomeFeed`, `ChatDetail`, `ProductDetail`, `Checkout`).
2. **Product** fills Section 1 (Goal, Priority, Outer 3-second job, KPIs).
3. **Design** fills Section 2 (5-Pose Layout, Vertical Side Rail, Responsive Rules, Motion, States).
4. **Engineering** fills Section 3 (Architecture/API, Stack Notes, State Persistence, Telemetry, Tasks).
5. **QA** signs off Section 4 (Verification Matrix & Edge Cases).
6. Link this spec directly from the Jira/Linear epic, Figma page, and PR description.

---

## Screen Metadata

| Field | Value |
|---|---|
| **Screen / Flow Name** | `[e.g., Inbox & Thread Detail]` |
| **App Category** | `[e.g., Messaging / E-Commerce / Social / Productivity]` |
| **Delivery Phase** | `[Phase A: Launch-Ready / Phase B: Fast-Follow / Phase C: Delight]` |
| **Audit Severity** | `[🔴 Breaking / 🟡 Suboptimal / 🟢 Compatible]` |
| **UI Stack** | `[SwiftUI / UIKit / Hybrid (SwiftUI + UIKit) / WKWebView / React Native / Flutter]` |
| **Owners** | PM: `@name` · Design: `@name` · Dev: `@name` · QA: `@name` |
| **Links** | Figma: `[link]` · Jira/Linear: `[link]` · PR(s): `[link]` |

---

## 1. Product Specification (PM)

### 1.1 Screen Objectives
- **Outer Display — 3-Second Job (Closed)**: What is the #1 fast, one-handed action a user needs when the device is closed?
  - `[Describe primary compact workflow]`
- **Inner Display — Expansion Value (Open)**: What additional context, hierarchy, or productivity gain justifies using the larger inner display?
  - `[e.g., Show list + detail side-by-side so user switches items without navigating back]`
- **Feature Parity Rule**: Confirm every action available on Inner Display is reachable on Outer Display (and vice versa).
  - [ ] Verified — no action hidden behind a pose-only gesture or dropped in compact width.

### 1.2 Success Metrics & Tracking Scope
| Metric | Target | Event / Property to Track |
|---|---|---|
| `[e.g., Zero layout/state bugs]` | `0 P0/P1 bugs` | Crashlytics / QA pass |
| `[e.g., Inner display engagement]` | `[X% sessions]` | `duo_screen_view` (`display: outer\|inner`, `pose`) |
| `[e.g., Rail overflow rate]` | `< [Y%] taps on ⋯` | `duo_rail_overflow_tap` (`screen`, `item_id`) |

### 1.3 Rollout & Risk Controls
- **Feature Flag Key**: `[e.g., ff_duo_inbox_split_view]` (Default: `OFF` → Internal → Beta → GA)
- **Fallback Behavior**: `[What renders if flag is OFF or on older iOS versions?]`

---

## 2. Design Specification (UX / UI)

### 2.1 Layout Transformation Across All 5 Poses
Specify exact layout behavior for each pose. Mark `N/A (uses system default)` if no custom pose adaptation is planned in the current phase.

| Pose | Orientation | Layout Pattern | Primary Area | Secondary Area / Controls | Key Constraint |
|---|---|---|---|---|---|
| **1. Closed (Outer)** | Portrait | `[e.g., Single-column Push]` | `[Full width content]` | `[Vertical Side Rail]` | `Compact width, thumb-reachable actions` |
| **2. Closed (Outer)** | Landscape | `[e.g., Single-column adaptive]` | `[Content respects rail]` | `[Vertical Side Rail]` | `No clipping on reduced height` |
| **3. Open Flat (Inner)** | Portrait / Landscape | `[e.g., Split View / 2-Col / ArrangementView]` | `[Left / Primary pane]` | `[Right / Detail pane]` | `Max-width 600–680pt for reading; even grid cols` |
| **4. Partially Folded (Book)** | Portrait (~120°) | `[e.g., Fold as gutter]` | `[Left panel]` | `[Right panel]` | `No interactive element or text across fold zone` |
| **5. Partially Folded (Laptop)** | Landscape (~90°) | `[e.g., Content top / Controls bottom]` | `[Top half: preview/feed]` | `[Bottom half: keyboard/controls]` | `Input bar pinned cleanly relative to fold` |
| **6. Standing (Tent)** | Landscape | `[e.g., Outer playback / N/A]` | `[Outer display content]` | `[Inner off or controls]` | `Glanceable legibility from distance` |

### 2.2 Vertical Side Rail & Controls Map
Define exact priority order (top → bottom) and icon strategy. Text labels may truncate or hide in vertical rail — every icon MUST be self-explanatory.

| Priority | Control / Action | Role | SF Symbol / Icon Asset | Visibility Priority | Notes (Badges / Behavior) |
|---|---|---|---|---|---|
| 1 | `[e.g., Back / Close]` | Navigation | `chevron.backward` | `required` (System) | Top of rail |
| 2 | `[e.g., Compose / Buy]` | Primary Action | `square.and.pencil` | `required` | Never overflows |
| 3 | `[e.g., Search]` | Action Group | `magnifyingglass` | `high` | Keep visible on Inner |
| 4 | `[e.g., Filter / Sort]` | Secondary | `line.3.horizontal.decrease` | `.low` | Allowed to overflow into `⋯` |

- **Bar Compression Strategy** (when vertical space is tight):
  - `[ ] Navigation-focused` (preserve Tab Bar, compress Toolbar to `⋯`)
  - `[ ] Task-focused` (preserve Toolbar, minimize Tab Bar)
- **FAB / Sticky CTA Audit**:
  - Does this screen have a FAB, floating player, or sticky bottom CTA? `[Yes / No]`
  - If Yes, how does it avoid colliding with the Vertical Side Rail and Fold Zone? `[Specify inset/anchor rule]`

### 2.3 Responsive & Visual Rules
- **Content Max-Width**: `[e.g., 640pt centered for single-column reading; N/A for full-bleed map]`
- **Grid Columns**: Outer = `[2]` · Inner = `[4]` (MUST be **even** when partially folded)
- **Split View Placeholder State**: `[What shows in the Detail pane when no item is selected?]`
- **Sheets / Modals / Popovers**: `[Adaptive detents; no hardcoded fixed pixel heights]`
- **Inner Camera Reserved Region**: `[Affected? Yes/No — behavior when inner camera activates]`
- **Transition & Motion**: `[How does layout animate on Open ↔ Close? Respect Reduced Motion = snap]`

---

## 3. Engineering Specification (Dev)

### 3.1 Architecture & Component Mapping
| Element | Current Implementation | Target Duo Implementation | Notes / Migration Risk |
|---|---|---|---|
| **Navigation Container** | `[e.g., NavigationStack / UINavigationController]` | `[e.g., NavigationSplitView / UISplitViewController]` | `[Preserve deep link routing]` |
| **Tab / Toolbar** | `[e.g., CustomBottomTabBar]` | `[e.g., Native TabView + ToolbarItem]` | `[Remove hardcoded height]` |
| **Primary Content** | `[e.g., 3-col UICollectionView]` | `[e.g., Adaptive even-column layout]` | `[Avoid UIScreen.main.bounds]` |
| **Secondary / Overlay** | `[e.g., Custom Bottom Sheet]` | `[e.g., ArrangementView + .arrangementViewStyle(.overlay) / UISheetPresentationController]` | `[Respect fold safe area]` |

### 3.2 Stack-Specific Implementation Notes
*(Keep the section relevant to this screen's stack; mark others N/A)*

- **SwiftUI (Primary)**:
  - Size class & safe area hooks: `@Environment(\.horizontalSizeClass)`, `GeometryReader.safeAreaInsets`
  - Toolbar priority (iOS 27.1+): `.toolbar { ToolbarItem(placement: .primaryAction) { ... }.visibilityPriority(.high) }`
  - State management: Prefer `@Observable` (Observation framework) so view state survives size-class transitions cleanly
  - Xcode Preview coverage: Add `#Preview` presets for Outer Compact, Inner Regular, and Folded states
- **UIKit (Primary / Legacy)**:
  - Trait observation: `registerForTraitChanges([UITraitHorizontalSizeClass.self, UITraitVerticalSizeClass.self])` + `viewSafeAreaInsetsDidChange()`
  - Visibility priority (iOS 27.1+): `UIBarButtonItem.visibilityPriority = .high / .standard / .low`
  - Remove `UIScreen.main.bounds` (deprecated in iOS 26/27) → use `view.bounds` / `windowScene?.screen` / `safeAreaLayoutGuide`
- **Cross-Platform / Hybrid (React Native / Flutter / WKWebView — if applicable)**:
  - **React Native**: Replace static `Dimensions.get('window')` with `useWindowDimensions()` hook; verify native navigation wrapper passes Duo safe-area insets cleanly.
  - **Flutter**: Drive breakpoints via `MediaQuery.sizeOf(context)` and `DisplayFeature` (`hinge` bounds) via `LayoutBuilder`; avoid locking `SystemChrome.setPreferredOrientations`.
  - **WKWebView**: Ensure `viewport-fit=cover`, responsive CSS (`@container` / fluid widths), and test JS resize events on fold/unfold without reloading the web page.

### 3.3 State Persistence Contract (Fold / Unfold Transition)
List every piece of state that MUST survive an Outer ↔ Inner transition without reset, flicker, or duplicate network requests:

| State Item | Storage Mechanism | Expected Behavior on Fold / Unfold |
|---|---|---|
| Scroll position | `[e.g., ScrollPosition / contentOffset]` | Preserved at same item/offset |
| Selected item / route | `[e.g., @SceneStorage / NavigationPath]` | Detail stays open; list appears beside it |
| Draft form / text input | `[e.g., ViewModel state]` | Unsaved text + cursor preserved |
| Active media playback | `[e.g., Shared PlayerController]` | Continues without pause or reload |
| Auth / Biometric session | `[e.g., Session-scoped token]` | Must NOT re-trigger Face ID on resize |

### 3.4 Telemetry Events to Implement
*(Aligned with [`analytics-tracking-plan.md`](./analytics-tracking-plan.md))*
- [ ] `duo_screen_view` — properties: `screen_name`, `display_mode` (`outer` / `inner`), `device_pose` (`closed` / `flat` / `book` / `laptop` / `tent`), `orientation`
- [ ] `duo_display_transition` — properties: `screen_name`, `from_display`, `to_display`, `transition_render_ms` (400ms debounce)
- [ ] `duo_rail_interaction` — properties: `screen_name`, `action_id`, `control_type` (`tab` / `toolbar`), `placement` (`visible_rail` / `overflow_menu`)
- [ ] `[Add screen-specific feature event]`

### 3.5 Engineering PR Pre-Merge Checklist
- [ ] Zero hardcoded screen widths (`UIScreen.main.bounds`, fixed pixel frames) introduced
- [ ] All toolbar/tab items have explicit icons & visibility priority
- [ ] State persists across Outer → Inner → Outer without redundant API calls
- [ ] Tested on iPhone Duo Simulator across all relevant poses + orientation changes
- [ ] Feature flag wraps Phase B/C enhancements cleanly

---

## 4. QA Verification & Sign-Off (QA)

### 4.1 Screen-Specific Acceptance Tests
- [ ] **Closed (Outer Portrait & Landscape)**: No clipping, vertical rail usable, 44pt min touch targets
- [ ] **Open Flat (Inner Portrait & Landscape)**: Split View / multi-column / max-width matches Section 2.1
- [ ] **Partially Folded (Book & Laptop)**: Zero content or interactive controls bisected by fold; keyboard behaves properly
- [ ] **State Transition (Open ↔ Close)**: Scroll, form input, modal, and media survive 10× rapid fold/unfold stress test
- [ ] **Accessibility**: VoiceOver reads Vertical Rail top-to-bottom with clear labels; Dynamic Type (AX3) & Reduced Motion pass
- [ ] **Edge Cases**: Split View multitasking with another app, Dark Mode switch, Low Power Mode, notification during transition

### 4.2 Sign-Off
| Role | Reviewer | Status | Date |
|---|---|---|---|
| Product | `[Name]` | ☐ Approved | |
| Design | `[Name]` | ☐ Approved | |
| Engineering | `[Name]` | ☐ Approved | |
| QA | `[Name]` | ☐ Verified | |

---

# Competitive Analysis: Foldable Device Ecosystems

This document compares the iPhone Duo design approach with Samsung Galaxy Fold
and Google Pixel Fold to provide PMs with competitive context. While this skill
is **exclusively focused on iPhone Duo and Apple HIG**, understanding competitor
approaches helps PMs make informed decisions about feature prioritization and
differentiation.

---

## Executive Comparison

| Dimension | iPhone Duo | Samsung Galaxy Z Fold | Google Pixel Fold |
|-----------|-----------|----------------------|-------------------|
| **Form Factor** | Book-style dual display | Book-style with cover display | Book-style with cover display |
| **Inner Display** | Seamless dual-panel | Single large foldable | Single large foldable |
| **Outer Display** | Full compact phone | Narrow cover screen (Fold 5: wider) | Wide cover screen |
| **Hinge** | Center fold, multi-pose | Center fold, Flex Mode | Center fold, tabletop mode |
| **OS Approach** | Size classes + automatic adaptation | Multi-window, App Continuity | Multi-window, tabletop mode |
| **Developer Effort** | Low (if using standard components) | Medium (explicit fold-aware APIs) | Medium (explicit fold-aware APIs) |
| **Design Philosophy** | Progressive enhancement | Feature maximalism | Clean integration |

---

## 1. Layout & Adaptation Philosophy

### iPhone Duo (Apple)
- **Philosophy**: "You're still designing for iPhone" — adaptive layouts scale
  naturally
- **Mechanism**: Size classes (compact/regular) + safe area insets handle most
  adaptation automatically
- **Developer effort**: Minimal if app already uses Auto Layout / SwiftUI
- **PM takeaway**: Lowest effort for compliant apps; biggest risk for apps with
  fixed layouts

### Samsung Galaxy Z Fold (Samsung/Android)
- **Philosophy**: Multi-window power user experience
- **Mechanism**: Explicit fold-aware APIs, `Jetpack WindowManager`, Activity
  embedding for dual-pane
- **Developer effort**: Moderate; requires explicit opt-in to fold-aware features
- **Unique features**:
  - **Flex Mode**: Bottom half as touchpad/controller when partially folded
  - **Multi-window**: Run two separate apps simultaneously
  - **App Continuity**: State handoff between cover and inner screen
  - **Taskbar**: Persistent bottom taskbar for quick app switching
- **PM takeaway**: Samsung has the most mature foldable ecosystem with features
  Apple is now introducing. Users migrating from Samsung expect these.

### Google Pixel Fold (Google/Android)
- **Philosophy**: Clean, simple fold-aware experience
- **Mechanism**: Same `Jetpack WindowManager` APIs, but with a focus on
  canonical layouts
- **Developer effort**: Similar to Samsung, uses shared Android APIs
- **Unique features**:
  - **Tabletop mode**: Content top, controls bottom when half-folded
  - **Canonical layouts**: Google-defined reference layouts for foldables
  - **Rear camera selfie**: Use high-quality rear camera with outer display as
    viewfinder
- **PM takeaway**: Google's approach is closest to Apple's in philosophy —
  clean, standard, less feature-heavy than Samsung

---

## 2. Navigation Pattern Comparison

| Pattern | iPhone Duo | Samsung Z Fold | Pixel Fold |
|---------|-----------|----------------|------------|
| **Tab bar** | Moves to vertical side rail | Stays at bottom (Android convention) | Stays at bottom |
| **Toolbar** | Moves to vertical side rail | Stays at top (Android convention) | Stays at top |
| **Navigation rail** | System-managed vertical rail | Material 3 NavigationRail (optional) | Material 3 NavigationRail (optional) |
| **Back navigation** | Side rail placement | System back button/gesture | System back button/gesture |
| **Split view** | NavigationSplitView (system) | Activity embedding / SlidingPaneLayout | Same as Samsung |
| **Multi-window** | Split View multitasking | Free-form multi-window | Same as Samsung |

### Key Differences for PMs

> **iPhone Duo's vertical control rail is unique**. Samsung and Pixel both keep
> navigation at the bottom of the screen (Android convention). Apple moves
> controls to the side to maximize vertical content space. This is the most
> significant UX difference between the platforms.

**Implication**: If your app is cross-platform, the Duo version will have a
fundamentally different navigation paradigm than the Android foldable version.
This requires separate UX thinking, not just responsive scaling.

---

## 3. Fold Awareness Comparison

| Feature | iPhone Duo | Samsung Z Fold | Pixel Fold |
|---------|-----------|----------------|------------|
| **Fold detection** | Safe area insets | WindowManager FoldingFeature | WindowManager FoldingFeature |
| **Content avoidance** | Automatic via reserved regions | Manual — developer checks fold bounds | Manual — developer checks fold bounds |
| **Flex/Laptop mode** | Supported via arrangement views | Flex Mode — explicit API | Tabletop mode — explicit API |
| **Tent mode** | Supported as a pose | Supported but no dedicated API | Not emphasized |
| **Fold animation** | System-managed transitions | Developer-managed | Developer-managed |

### Key Differences for PMs

> **Apple automates more**. On Samsung and Pixel, developers explicitly check
> for fold state and adjust. On iPhone Duo, the system handles most of this
> through safe areas and arrangement views. This means:
> - Less engineering effort for Apple conversion
> - But also less granular control for custom fold experiences
> - Samsung's Flex Mode has years of user expectation (camera preview on top,
>   controls on bottom)

---

## 4. Multitasking Comparison

| Feature | iPhone Duo | Samsung Z Fold | Pixel Fold |
|---------|-----------|----------------|------------|
| **Split screen** | Split View (2 apps) | Multi-window (up to 3 apps) | Multi-window (2 apps) |
| **Floating window** | No | Yes (pop-up view) | No (removed in Pixel 9) |
| **Drag & drop** | Between apps in Split View | Between apps and windows | Between apps in split |
| **App pairs** | Not explicitly supported | Edge Panel app pairs | Not supported |

### Key Differences for PMs

> Samsung's multitasking is significantly more complex. iPhone Duo simplifies to
> standard Split View, which means your app shares the screen with one other
> app. Design for half-screen scenarios.

---

## 5. Camera & Media Comparison

| Feature | iPhone Duo | Samsung Z Fold | Pixel Fold |
|---------|-----------|----------------|------------|
| **Cover screen camera** | Always visible, corner-mounted | Cover screen camera | Cover screen camera |
| **Inner camera** | Behind-display, hidden until active | Under-display or pinhole | Pinhole |
| **Rear selfie** | Not mentioned in HIG | Supported (use main camera + cover preview) | Supported (signature feature) |
| **Camera reserved region** | Dynamic — inner cam appears only when active | Fixed pinhole | Fixed pinhole |

### Key Differences for PMs

> iPhone Duo's behind-display inner camera is unique — it only creates a
> reserved region when the camera is active. This is cleaner than Samsung/Pixel's
> permanent camera cutout on the inner display.

---

## 6. App Ecosystem Maturity

| Metric | iPhone Duo | Samsung Z Fold | Pixel Fold |
|--------|-----------|----------------|------------|
| **Market presence** | New (2026) | 5th generation (since 2019) | 2nd generation (since 2023) |
| **Optimized apps** | Growing (iOS ecosystem adapts fast) | ~1000+ optimized (Samsung claims) | Limited (relies on Android adaptive) |
| **Developer tools** | SwiftUI/UIKit (mature) | Jetpack WindowManager (mature) | Same as Samsung |
| **Design guidelines** | New HIG section (Sept 2026) | Established fold UX guidelines | Material Design foldable guidance |
| **User expectations** | Unestablished (new device) | High (5 years of foldable use) | Moderate |

### PM Implications

1. **First-mover advantage on iOS**: Early Duo-optimized apps will stand out in
   the App Store. Samsung's ecosystem is crowded; Apple's is fresh.
2. **Lower user expectations**: Duo users won't have preconceived foldable
   expectations (unlike Samsung users). You have room to define the experience.
3. **BUT Samsung users who switch will expect**: Flex Mode-like features,
   multi-window, app continuity. Plan for this feedback.

---

## 7. Differentiation Opportunities

### What iPhone Duo Does Better (Leverage These)
1. **Automatic adaptation**: Standard SwiftUI/UIKit apps resize gracefully with
   minimal code changes
2. **Vertical control rail**: More content space than Android's bottom-bar
   approach
3. **Behind-display camera**: Cleaner inner display without permanent cutout
4. **System-level fold handling**: Less developer effort for fold-aware layouts
5. **Apple ecosystem integration**: Continuity with Mac, iPad, Apple Watch

### What Competitors Do Better (Address These)
1. **Samsung Flex Mode**: Years of established UX for half-folded use → Consider
   arrangement views for similar experiences
2. **Samsung multi-window**: Power users expect to run multiple apps → Your
   app should handle Split View gracefully
3. **Pixel rear selfie**: Popular camera feature → Not available on Duo but
   inner camera quality may compensate
4. **Samsung app pairs**: Quick launch of two apps together → Not an Apple
   feature; focus on single-app excellence

---

## 8. Cross-Platform Conversion Strategy

If your app exists on both iOS and Android, consider this approach:

### Shared Decisions
- Content hierarchy (what to show side-by-side) is the same across platforms
- Information architecture changes apply equally
- User research on foldable usage patterns applies to both

### Platform-Specific Decisions
| Decision | iPhone Duo | Android Foldable |
|----------|-----------|-----------------|
| Navigation pattern | Vertical rail (Apple mandate) | Bottom nav + optional NavRail |
| Fold-aware layout | Arrangement views, safe areas | WindowManager FoldingFeature |
| Split view API | NavigationSplitView | Activity embedding |
| Multitasking | Split View only | Multi-window, pop-up |
| Design system | Apple HIG + SF Symbols | Material Design 3 |

### PM Recommendations
1. **Do the content strategy once**: Decide which content pairs well for split
   view on both platforms simultaneously
2. **Design navigation separately**: The vertical rail on Duo is fundamentally
   different from Android navigation patterns
3. **Test on real devices**: Foldable UX cannot be fully validated on simulators;
   budget for device acquisition
4. **Sequence wisely**: If your Android app already supports foldables, you have
   a content blueprint. If not, starting with iPhone Duo (less effort due to
   system automation) may be more efficient.

---

## 9. iPad vs. iPhone Duo Inner Display

Many stakeholders will ask: "Isn't the Duo inner display just a small iPad?"
Here's the comparison:

| Dimension | iPad (10th gen) | iPhone Duo (Inner) |
|-----------|----------------|-------------------|
| **Display size** | 10.9" | ~7.5" (estimated) |
| **Width class** | Regular (always) | Regular (open) / Compact (closed) |
| **Multitasking** | Slide Over, Split View, Stage Manager | Split View only |
| **Navigation** | Standard bottom tab or sidebar | Vertical side rail (unique to Duo) |
| **Keyboard** | Full-size floating or docked | Standard + Laptop mode (fold split) |
| **Use context** | Desk, couch, dedicated usage | On-the-go, pocketable, quick glances |

### Key Differences for PMs
1. **iPad is always "open"** — users expect full-featured layouts at all times.
   Duo requires TWO layout strategies (compact outer + regular inner).
2. **iPad sidebar ≠ Duo side rail** — iPad sidebar is a content navigation
   pattern. Duo's side rail is a system-level control surface.
3. **iPad apps that already use `NavigationSplitView` are 80% Duo-ready** —
   This is the strongest indicator of conversion readiness.
4. **Don't ship the iPad layout on Duo** — The inner display is smaller than
   iPad. Layouts designed for 10.9" will feel cramped at ~7.5". Adjust
   spacing, font sizes, and content density.

---

## 10. Best-in-Class Foldable App Case Studies

Real-world examples of apps that handle foldable devices well on Android,
offering lessons for iPhone Duo conversion.

### 10.1 Microsoft Outlook (Samsung Fold)
**What they did right:**
- Email list + reading pane split view on inner display
- Compose window in laptop mode (content top, keyboard bottom)
- Calendar view expands to show week view on inner display
- Seamless state transition between cover and inner display

**Lesson for Duo**: Email/productivity apps should prioritize Split View above
all other features. It's the single biggest UX win.

### 10.2 YouTube (Samsung Fold / Pixel Fold)
**What they did right:**
- Video plays at native aspect ratio (no stretching)
- Flex Mode: video on top half, controls + comments on bottom half
- Landscape inner display shows video + related videos side-by-side
- PiP continues when folding the device

**Lesson for Duo**: Video apps should map Flex Mode → Laptop Mode directly.
Use ArrangementView for the video + comments split.

### 10.3 Google Maps (Pixel Fold)
**What they did right:**
- Map expands to fill inner display
- Search results appear as a persistent side panel (not a bottom sheet)
- Turn-by-turn navigation adapts to wider display
- Tabletop mode shows map on top, directions on bottom

**Lesson for Duo**: Map apps gain the most from Split View (map + list).
Bottom sheets should be reviewed — they may interact poorly with the fold.

### 10.4 Samsung Notes (Samsung Fold)
**What they did right:**
- Note list + editor split view on inner display
- Drawing canvas expands to full inner display
- Flex Mode: canvas on top, tool palette on bottom
- Multi-window: Notes + Browser side-by-side for research

**Lesson for Duo**: Note/document apps should use `NavigationSplitView` for
list + editor, and ArrangementView for canvas + tools.

### 10.5 Spotify (Samsung Fold)
**What they did right:**
- Now Playing expands to show lyrics + album art on inner display
- Queue management visible alongside player controls
- Flex Mode: album art on top, controls on bottom
- Cover display shows compact Now Playing widget

**Lesson for Duo**: Music apps should use Arrangement View (album art + lyrics)
and optimize outer display for glanceable Now Playing.
