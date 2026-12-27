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

> **Active Role Pack: Quality Assurance (QA Mode)**
> Default to Track 4 QA verification (5-Pose Test Matrix, Outer ↔ Inner transition stress tests, Accessibility, Edge Cases, and Severity Triage).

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

# iPhone Duo — QA Testing Guide

Structured testing guide for Quality Assurance teams validating iPhone Duo
app conversions. Covers all device poses, transition scenarios, edge cases,
and regression tests.

---

## 1. Test Environment Setup

### Required Tools
- Xcode 27+ with iPhone Duo Simulator (iOS 27.1+)
- Physical iPhone Duo device (for final validation — simulator cannot fully
  replicate fold haptics and hinge angles)
- Screen recording enabled for bug documentation
- Accessibility Inspector for VoiceOver testing

### Pre-Test Checklist
- [ ] App builds and runs on iPhone Duo simulator
- [ ] Simulator fold controls are accessible (Debug → Simulate Fold)
- [ ] Both outer and inner displays render content
- [ ] No immediate crashes on launch

---

## 2. Pose Testing Matrix

Test the app in every device pose. For each pose, verify:
- Layout renders correctly
- All controls are accessible
- Content is readable
- Touch targets meet 44pt minimum

### 2.1 Closed (Outer Display)
| # | Test Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | Launch app on outer display | App renders in compact width with vertical side rail | |
| 2 | Navigate through all tabs | All tabs accessible in vertical rail | |
| 3 | Scroll through content | Smooth scrolling, content fills width | |
| 4 | Open a detail screen | Standard push navigation works | |
| 5 | Interact with toolbar items | All items accessible (visible or overflow) | |
| 6 | Rotate to landscape | Layout adapts, no clipping | |

### 2.2 Open Flat (Inner Display)
| # | Test Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | Open device from closed | Layout transitions smoothly to regular width | |
| 2 | Split View appears (if applicable) | List + Detail shown side-by-side | |
| 3 | Grid adjusts column count | Even number of columns displayed | |
| 4 | Content max-width | Text and images don't stretch to full width | |
| 5 | Tab bar position | Correct placement for current orientation | |
| 6 | Rotate to landscape | Layout adapts, split view adjusts | |

### 2.3 Partially Folded — Book Mode
| # | Test Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | Fold device to ~120° | Content avoids fold region | |
| 2 | Grid layout | Even columns, fold acts as divider | |
| 3 | Scroll through content | No content hidden behind fold | |
| 4 | Interactive elements near fold | No buttons/links in fold zone | |
| 5 | Text readability | Text wraps away from fold | |

### 2.4 Partially Folded — Laptop Mode
| # | Test Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | Fold device to ~90° (laptop) | Top: content, Bottom: controls | |
| 2 | Keyboard appears | Keyboard on bottom half, content on top | |
| 3 | Input bar position | Above keyboard, below fold | |
| 4 | Scroll while typing | Top content scrolls independently | |
| 5 | Dismiss keyboard | Content reclaims full inner display | |

### 2.5 Tent Mode
| # | Test Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | Place device in tent position | Outer display shows content | |
| 2 | Media playback | Video/audio plays on outer display | |
| 3 | Controls | If applicable, controls accessible | |

---

## 3. Transition Testing (CRITICAL)

These tests verify the most common failure point: state persistence during
device open/close transitions.

### 3.1 Outer → Inner Transitions
| # | Scenario | Expected Result | Pass/Fail |
|---|----------|-----------------|-----------|
| 1 | Open while scrolled 50% down a list | Scroll position preserved exactly | |
| 2 | Open while viewing a detail screen | Detail stays visible (+ list pane appears if Split View) | |
| 3 | Open while typing in a text field | Text input preserved, cursor position maintained | |
| 4 | Open while a modal/sheet is displayed | Modal stays presented or gracefully adapts | |
| 5 | Open while playing audio | Audio continues without interruption | |
| 6 | Open while playing video | Video continues, player adapts to wider display | |
| 7 | Open while a menu/popover is shown | Menu repositions or dismisses cleanly | |
| 8 | Open while a loading spinner is active | Loading continues, no duplicate requests | |

### 3.2 Inner → Outer Transitions (Closing)
| # | Scenario | Expected Result | Pass/Fail |
|---|----------|-----------------|-----------|
| 1 | Close while in Split View | Collapses to current detail pane (or list) | |
| 2 | Close while scrolled in a grid | Grid reduces columns, scroll position approximate | |
| 3 | Close while typing | Text preserved, keyboard may re-layout | |
| 4 | Close while a sheet is half-expanded | Sheet adapts to compact width | |
| 5 | Close rapidly (quick snap shut) | No crash, no data loss | |

### 3.3 Rapid Transitions (Stress Test)
| # | Scenario | Expected Result | Pass/Fail |
|---|----------|-----------------|-----------|
| 1 | Open and close 10 times rapidly | No memory leak, no crash | |
| 2 | Open halfway, close, open fully | Correct layout at each stage | |
| 3 | Rotate while opening | Layout resolves to correct state | |

---

## 4. Navigation & Controls Testing

### 4.1 Vertical Side Rail
| # | Test Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | All tab items visible | Icons display correctly in vertical orientation | |
| 2 | Tab overflow (5+ items) | Overflow items accessible via ⋯ menu | |
| 3 | Active tab indicator | Clear highlight on selected tab in vertical rail | |
| 4 | Toolbar items priority | High-priority items visible, low-priority overflow | |
| 5 | Overflow menu | Tapping ⋯ shows all overflowed items | |
| 6 | Long-press on tab items | Expected behavior (if applicable) | |

### 4.2 Floating Action Buttons
| # | Test Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | FAB position on outer display | Not overlapping with side rail | |
| 2 | FAB position on inner display | Not overlapping with side rail or fold | |
| 3 | FAB tap target | Meets 44pt minimum on all displays | |

---

## 5. Accessibility Testing

### 5.1 VoiceOver
| # | Test Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | Navigate side rail with VoiceOver | All items announced with descriptive labels | |
| 2 | Reading order in vertical rail | Top-to-bottom matches visual order | |
| 3 | Focus moves correctly after transition | Focus doesn't jump to unexpected element on open/close | |
| 4 | Overflow menu accessible | VoiceOver can open and navigate overflow items | |

### 5.2 Dynamic Type
| # | Test Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | Large text in vertical rail | Labels scale or hide gracefully | |
| 2 | Large text in Split View | Both panes remain usable | |
| 3 | Extra large text on outer display | Content doesn't clip or overlap | |

### 5.3 Reduced Motion
| # | Test Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | Open/close transitions with reduced motion | Instant transition, no animation | |
| 2 | Layout changes respect reduced motion | No sliding/fading, just snap | |

---

## 6. Performance Testing

| # | Metric | Target | How to Measure |
|---|--------|--------|----------------|
| 1 | Frame rate during fold/unfold | ≥ 60 FPS | Instruments → Core Animation |
| 2 | Memory usage delta (open vs closed) | < 10% increase | Instruments → Allocations |
| 3 | Layout computation time | < 16ms per frame | Instruments → Time Profiler |
| 4 | App launch time on outer display | < 2s | Instruments → App Launch |
| 5 | Split View render time | < 100ms | Custom timing + Instruments |

---

## 7. Edge Cases

| # | Edge Case | Expected Result | Pass/Fail |
|---|-----------|-----------------|-----------|
| 1 | Low Power Mode active | App still adapts layout (no degradation) | |
| 2 | Background app returns to foreground on different display | Correct layout for current display | |
| 3 | Notification received during fold transition | Alert displays correctly | |
| 4 | Screenshot taken during transition | Clean capture, no artifacts | |
| 5 | Split View with another app (multitasking) | App handles half-screen gracefully | |
| 6 | Dark Mode on one display, switching | Consistent dark mode across transition | |
| 7 | Keyboard with third-party input method | Layout still correct with non-system keyboard | |

---

# iPhone Duo Audit Report — Output Template

Use this standardized format for all Phase 1 App Audit outputs. This ensures
consistent, comparable reports across different apps and AI tools.

---

## Template

```markdown
# iPhone Duo Conversion — Phase 1 App Audit Report

**Product**: [App Name]
**Input Analyzed**: [N] UI Screenshots ([list screen names])
**Audit Date**: [Date]
**Target Platform**: iPhone Duo (iOS 27.1+ / Xcode 27)

---

## 📊 Executive Summary

[1-2 paragraphs summarizing the app's overall Duo readiness.
Mention the most critical breaking issue and the biggest opportunity.]

**Overall Readiness Rating**: [Choose one]
- 🟢 **Duo-Ready** (0 🔴, ≤2 🟡): Ship as-is, enhance later
- 🟡 **Needs Work** (1–3 🔴 or 3+ 🟡): Fix breaking issues before launch
- 🔴 **Major Rework** (4+ 🔴): Significant redesign required

**Counts**: [X] 🔴 Breaking, [Y] 🟡 Suboptimal, [Z] 🟢 Compatible

---

## 📱 Screen-by-Screen Analysis

### Screen 1: [Screen Name]
*Current UI: [Brief description of the screen's current layout]*

| Element | Finding | Severity | Recommendation |
|---------|---------|----------|----------------|
| [UI Element] | [What's wrong/right] | 🔴/🟡/🟢 | [Specific fix] |
| [UI Element] | [What's wrong/right] | 🔴/🟡/🟢 | [Specific fix] |

[Repeat for each screen analyzed]

---

## 📋 Category Scoring Matrix

| Category | 🔴 Breaking | 🟡 Suboptimal | 🟢 Compatible |
|----------|-------------|---------------|---------------|
| Layout & Responsiveness | [count] | [count] | [count] |
| Navigation & Controls | [count] | [count] | [count] |
| Content Hierarchy | [count] | [count] | [count] |
| Media & Camera | [count] | [count] | [count] |
| State & Continuity | [count] | [count] | [count] |
| Games & Immersive | [count] | [count] | [count] |
| **Total** | **[X]** | **[Y]** | **[Z]** |

---

## 🚀 Top 3 "Wow Factor" Opportunities

1. **[Feature Name]**: [1-2 sentence description of the opportunity
   and why it would impress users/Apple]
2. **[Feature Name]**: [Description]
3. **[Feature Name]**: [Description]

---

## 🔧 Engineering Questions for Tech Lead

Before proceeding to Phase 2 (PRD), share these questions with your
engineering team:

1. [Specific technical question based on audit findings]
2. [Specific technical question]
3. [Specific technical question]

---

## ➡️ Recommended Next Step

[State whether to proceed to Phase 2 PRD, or if additional screenshots
are needed, or if the app needs investigation before proceeding.]
```

---

## Severity Classification Rules

Use these rules to ensure consistent severity ratings across audits:

### 🔴 Breaking (Will malfunction on Duo)
Assign 🔴 when:
- UI element uses hardcoded pixel widths that cannot adapt
- Grid uses odd column count (will be bisected by fold)
- Tab bar has 5+ items with text labels (will truncate in vertical rail)
- Custom navigation bar with hardcoded height
- Content positioned at absolute screen edges (ignores safe areas)
- Any full-screen video at non-standard aspect ratio without adaptation
- App is portrait-locked with no landscape support

### 🟡 Suboptimal (Works but misses Duo capabilities)
Assign 🟡 when:
- App uses push navigation where Split View would be better
- Content fills full width without max-width constraint on inner display
- Toolbar items could benefit from priority ordering but aren't
- Keyboard/input bar doesn't account for fold region
- No secondary content panel where one would improve UX
- Standard components used but not optimized for width

### 🟢 Compatible (Works well, no changes needed)
Assign 🟢 when:
- Uses standard system components (UITabBarController, NavigationSplitView)
- Content uses Auto Layout / SwiftUI layout with flexible constraints
- Already supports iPad multitasking (strong indicator of Duo readiness)
- Images and media use aspect-fit or responsive sizing
- State restoration is implemented for background/foreground transitions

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

# iPhone Duo — User Stories Catalog

Pre-built user stories organized by feature area. Select applicable stories
based on your app's audit findings. Each story includes acceptance criteria
and a MoSCoW priority recommendation.

---

## How to Use This Catalog

1. Review each category and select stories relevant to your app
2. Customize the `[App-specific]` placeholders
3. Adjust MoSCoW priority based on your app's audit severity
4. Add acceptance criteria specific to your content/features

### MoSCoW Legend
- **Must** — Required for Duo launch (blocks release if missing)
- **Should** — Expected in first Duo-optimized release
- **Could** — Nice-to-have enhancement
- **Won't** — Explicitly out of scope for this cycle

---

## Category 1: Layout Adaptation

### US-1.1: Responsive Layout on Both Displays
**As a** user,
**I want** the app to display properly on both the outer and inner displays,
**so that** I can use it comfortably whether the device is open or closed.

**Priority**: Must

**Acceptance Criteria**:
- [ ] No content clipping, overlapping, or horizontal scrolling on outer display
- [ ] No excessive whitespace or undersized content on inner display
- [ ] Layout adjusts smoothly when opening/closing the device (no jumps or flashes)
- [ ] All text remains readable at all display sizes
- [ ] Touch targets meet minimum 44pt requirement on both displays

### US-1.2: Adaptive Grid Layout
**As a** user viewing [App-specific: grid content, e.g., photo gallery, product grid],
**I want** the grid to show more columns on the inner display,
**so that** I can browse more content at once when the device is open.

**Priority**: Should

**Acceptance Criteria**:
- [ ] Grid shows [2] columns on outer display (compact width)
- [ ] Grid shows [4+] columns on inner display (regular width)
- [ ] Column count is always EVEN when device is partially folded (avoids fold bisecting content)
- [ ] Grid transition animates smoothly during open/close
- [ ] Item sizes remain proportional and touch-friendly

### US-1.3: Fold-Aware Content Positioning
**As a** user holding the device partially open,
**I want** content to avoid the center fold area,
**so that** nothing important is hidden by the hinge.

**Priority**: Should

**Acceptance Criteria**:
- [ ] No text, buttons, or interactive elements positioned across the fold region
- [ ] Content reflows to distribute evenly on both sides of the fold
- [ ] Images/media that would span the fold are repositioned or resized
- [ ] The fold region is handled via safe area insets (not hardcoded)

---

## Category 2: Navigation & Vertical Controls

### US-2.1: Vertical Tab Bar Adaptation
**As a** user,
**I want** the tab bar to display as a vertical rail on the side,
**so that** I have maximum vertical space for content.

**Priority**: Must

**Acceptance Criteria**:
- [ ] Tab bar appears on the side (not bottom) on outer display
- [ ] Tab bar appears on the side in landscape on inner display
- [ ] Tab bar appears at the bottom in portrait on inner display
- [ ] All tab items are accessible (visible or via overflow)
- [ ] Active tab state is clearly indicated in vertical orientation
- [ ] Tab icons are clear without text labels (or labels fit in vertical bar)

### US-2.2: Toolbar Vertical Layout
**As a** user,
**I want** toolbar actions to be accessible in the vertical side rail,
**so that** I can perform all actions regardless of device pose.

**Priority**: Must

**Acceptance Criteria**:
- [ ] Primary actions (e.g., Compose, Save, Share) are always visible in the rail
- [ ] Secondary actions overflow into system overflow menu
- [ ] Overflow menu is discoverable and accessible
- [ ] Toolbar items use symbols/icons (not text-only buttons)
- [ ] Item order is consistent: navigation → prominent actions → groups → remaining

### US-2.3: Control Proximity to Content
**As a** user working with [App-specific: split view content],
**I want** controls to appear near the content they affect,
**so that** I don't have to reach across the screen.

**Priority**: Should

**Acceptance Criteria**:
- [ ] List-specific controls stay near the list pane (not the detail pane)
- [ ] Detail-specific controls stay near the detail pane
- [ ] Controls don't jump between panes when the layout changes
- [ ] Control grouping is logical and consistent across poses

---

## Category 3: Split View & Content Hierarchy

### US-3.1: Split View for Master-Detail
**As a** user with the device open,
**I want** to see [App-specific: list and detail, e.g., inbox and email body]
side by side,
**so that** I can browse and read without navigating back and forth.

**Priority**: Should

**Acceptance Criteria**:
- [ ] List pane visible alongside detail pane on inner display
- [ ] List collapses to single-pane on outer display
- [ ] Selected item in list highlights and updates detail pane
- [ ] Scroll position in list is preserved when switching between displays
- [ ] Navigation state is consistent (opening device doesn't lose context)

### US-3.2: Arrangement View — Split
**As a** user viewing [App-specific: map + list, video + comments],
**I want** to see both views simultaneously when the device is open,
**so that** I can reference both pieces of information at once.

**Priority**: Could

**Acceptance Criteria**:
- [ ] Primary view occupies one side, secondary view occupies the other
- [ ] Split direction matches device orientation (horizontal when wider, vertical when taller)
- [ ] Both views are independently scrollable
- [ ] Collapsing (closing device) shows only the primary view
- [ ] State in both views is preserved during open/close transitions

### US-3.3: Arrangement View — Overlay
**As a** user viewing [App-specific: content with floating panel, e.g., reading
with notes, photo with editing tools],
**I want** the overlay panel to sit side-by-side when the device is partially folded,
**so that** I have unobstructed access to both content and tools.

**Priority**: Could

**Acceptance Criteria**:
- [ ] Overlay layers on top of primary when device is flat/closed
- [ ] Overlay moves to side-by-side when device is partially folded
- [ ] Transition between overlay and side-by-side is smooth
- [ ] Both views remain interactive in side-by-side mode
- [ ] Closing the overlay returns to single primary view

---

## Category 4: State & Continuity

### US-4.1: Seamless Display Transition
**As a** user,
**I want** my current state to be preserved when I open or close the device,
**so that** I don't lose my place or have to re-navigate.

**Priority**: Must

**Acceptance Criteria**:
- [ ] Scroll position is preserved
- [ ] Selected item/tab remains selected
- [ ] Form input is not lost
- [ ] Media playback continues without interruption
- [ ] Modal/sheet state is preserved (or gracefully dismissed)
- [ ] No loading spinners or data re-fetch on display change

### US-4.2: Consistent Feature Access
**As a** user,
**I want** all features to be available regardless of how I hold the device,
**so that** I never discover a feature I can't access in my current pose.

**Priority**: Must

**Acceptance Criteria**:
- [ ] Every action available on inner display is also available on outer display
- [ ] Every action available in portrait is also available in landscape
- [ ] Controls that overflow are accessible via overflow menu
- [ ] No features are hidden behind pose-specific gestures

---

## Category 5: Camera & Media

### US-5.1: Camera Region Handling
**As a** user using [App-specific: camera feature],
**I want** the UI to properly handle the camera cutout regions,
**so that** no controls or content are obscured.

**Priority**: Must (if app uses camera)

**Acceptance Criteria**:
- [ ] Outer camera region is avoided for interactive elements
- [ ] Inner camera region activates only when camera is in use
- [ ] UI shifts to accommodate inner camera without jarring layout change
- [ ] Camera viewfinder fills appropriate display area based on device pose

### US-5.2: Enhanced Media Viewing
**As a** user viewing [App-specific: photos, videos, documents],
**I want** media to take advantage of the larger inner display,
**so that** I can see more detail and context.

**Priority**: Should

**Acceptance Criteria**:
- [ ] Media expands to fill inner display width
- [ ] Metadata/info panel can appear alongside media on inner display
- [ ] Zooming/panning behavior adapts to display size
- [ ] Media transitions smoothly between display sizes

---

## Category 6: Games & Immersive

### US-6.1: Full-Screen Game Adaptation
**As a** gamer,
**I want** the game to fill the entire screen on any display,
**so that** I get an immersive experience without black bars.

**Priority**: Must (if app is a game)

**Acceptance Criteria**:
- [ ] Game fills outer display without letterboxing
- [ ] Game fills inner display without letterboxing
- [ ] Controls scale appropriately for each display size
- [ ] Text remains readable on both displays
- [ ] Performance is consistent across both displays
- [ ] Touch input regions adapt to display size

### US-6.2: Pose-Aware Game Controls
**As a** gamer using the device in laptop/tent pose,
**I want** game controls to adapt to the fold position,
**so that** I can use the bottom panel for controls and top panel for the game view.

**Priority**: Could

**Acceptance Criteria**:
- [ ] Controls relocate to bottom panel when in laptop pose
- [ ] Game view fills top panel
- [ ] Transition between poses is smooth (no game interruption)
- [ ] Player can configure control placement preferences

---

## Category 7: Accessibility

### US-7.1: Accessible Vertical Controls
**As a** user with accessibility needs,
**I want** the vertical control rail to work with VoiceOver and assistive technologies,
**so that** I can navigate the app on Duo.

**Priority**: Must

**Acceptance Criteria**:
- [ ] All vertical rail items have descriptive accessibility labels
- [ ] VoiceOver reading order follows the visual top-to-bottom order
- [ ] Focus follows the correct sequence through vertical controls
- [ ] Dynamic Type settings are respected in the vertical rail
- [ ] Switch Control and other input methods work with vertical layout

---

## Quick Reference: Story Selection by App Type

| App Type | Must Stories | Should Stories | Could Stories |
|----------|-------------|---------------|---------------|
| **Social/Messaging** | 1.1, 2.1, 2.2, 4.1, 4.2, 7.1 | 3.1, 5.2, 1.2 | 3.2, 3.3 |
| **Productivity** | 1.1, 2.1, 2.2, 4.1, 4.2, 7.1 | 3.1, 3.2, 2.3 | 3.3, 6.2 |
| **E-Commerce** | 1.1, 1.2, 2.1, 4.1, 4.2, 7.1 | 3.1, 5.2, 2.2 | 1.3, 3.2 |
| **Media/Entertainment** | 1.1, 2.1, 4.1, 5.2, 7.1 | 3.2, 3.3, 1.3 | 6.2 |
| **Games** | 1.1, 6.1, 4.1, 7.1 | 6.2, 1.3 | 3.2 |
| **Camera/Photo** | 1.1, 5.1, 5.2, 4.1, 7.1 | 3.2, 2.1 | 1.3, 3.3 |
| **Maps/Navigation** | 1.1, 2.1, 4.1, 7.1 | 3.2, 1.3, 5.2 | 3.3, 2.3 |
| **Reading/News** | 1.1, 2.1, 4.1, 7.1 | 3.1, 1.3, 5.2 | 3.3 |
