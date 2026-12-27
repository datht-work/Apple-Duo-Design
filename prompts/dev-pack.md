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

> **Active Role Pack: Engineering (Dev Mode — Active Coding)**
> Default to Track 4 (Codebase/PR audit, Native SwiftUI & UIKit implementation primary + Hybrid/Cross-Platform support, State Persistence & Telemetry contracts).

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

# iPhone Duo Conversion — Engineering Handoff Guide

This document bridges the gap between PM output (PRD, Audit) and Engineering
action. Use it to translate PM findings into specific technical tasks.

---

## How to Use This Document

1. **After Phase 2 (PRD)**: PM shares the Audit Report + PRD with the
   Engineering Lead.
2. **Engineering Lead reviews this document** alongside the PRD to create
   Jira tickets / technical tasks.
3. **Each section maps to a PRD requirement** and provides the specific
   API, pattern, or code change needed.

---

## 1. Vertical Side Rail Migration

### What PM Said
> "Tab bar and toolbar need to work in vertical layout."

### What Engineering Needs to Do

#### If using SwiftUI:
```swift
// TabView automatically adapts to vertical rail on Duo.
// Use the modern Tab API with SF Symbols (iOS 18+ / iOS 27.1+):
TabView {
    Tab("Home", systemImage: "house.fill") {
        HomeView()
    }
    Tab("Search", systemImage: "magnifyingglass") {
        SearchView()
    }
}
// ✅ SF Symbols display clearly in the Vertical Side Rail
// ❌ Avoid text-only tabs or legacy .tabItem { Text(...) } — they truncate
```

#### If using UIKit:
```swift
// UITabBarController handles vertical rail automatically.
// Ensure each tab uses an image:
let homeTab = UITabBarItem(
    title: "Home",
    image: UIImage(systemName: "house.fill"),
    selectedImage: UIImage(systemName: "house.fill")
)
// Title may be hidden in vertical mode — icon must be self-explanatory
```

#### Toolbar Priority (Critical):
```swift
// SwiftUI (iOS 27.1+): Set ToolbarItemVisibilityPriority (.high / .automatic / .low)
.toolbar {
    ToolbarItem(placement: .primaryAction) {
        Button("Compose", systemImage: "square.and.pencil") { }
    }
    .visibilityPriority(.high)

    ToolbarItem(placement: .secondaryAction) {
        Button("Filter", systemImage: "line.3.horizontal.decrease") { }
    }
    .visibilityPriority(.low)
}
// .high = stays visible in the vertical rail longest
// .low  = overflows into ToolbarOverflowMenu (⋯) first
```

```swift
// UIKit (iOS 27.1+): Set UIBarButtonItemVisibilityPriority (.high / .standard / .low)
let composeButton = UIBarButtonItem(/* ... */)
composeButton.visibilityPriority = .high      // Preserved longest in rail
let filterButton = UIBarButtonItem(/* ... */)
filterButton.visibilityPriority = .low        // Overflows to ⋯ first
```

### Checklist
- [ ] Replace all text-only tab items with SF Symbol icons
- [ ] Set `visibilityPriority` for all toolbar items
- [ ] Test overflow menu accessibility
- [ ] Verify tab bar displays correctly on outer display (compact)
- [ ] Verify tab bar displays correctly on inner display (regular)

---

## 2. Split View Implementation

### What PM Said
> "Show list and detail side-by-side on the inner display."

### What Engineering Needs to Do

#### SwiftUI (Preferred):
```swift
NavigationSplitView {
    // Sidebar / List pane
    List(items) { item in
        NavigationLink(value: item) {
            ItemRow(item: item)
        }
    }
    .navigationTitle("Inbox")
} detail: {
    // Detail pane
    if let selectedItem {
        ItemDetailView(item: selectedItem)
    } else {
        Text("Select an item")
    }
}
// Automatically shows split on inner display,
// collapses to stack on outer display
```

#### UIKit:
```swift
let splitVC = UISplitViewController(style: .doubleColumn)
splitVC.setViewController(listVC, for: .primary)
splitVC.setViewController(detailVC, for: .secondary)
// Set preferred display mode:
splitVC.preferredDisplayMode = .oneBesideSecondary
```

### Checklist
- [ ] Identify all push-navigation flows that are master → detail
- [ ] Replace `NavigationStack` with `NavigationSplitView` where applicable
- [ ] Ensure detail pane has a placeholder state ("Select an item")
- [ ] Test state persistence when switching between split and stack modes
- [ ] Verify selected item highlighting in list pane

---

## 3. Arrangement Views (New Duo Pattern)

### What PM Said
> "Show video + comments side-by-side" or "Show map + list together."

### What Engineering Needs to Do

```swift
// ArrangementView is introduced in iOS 27.1+ (Xcode 27) for iPhone Duo
ArrangementView {
    // Primary view (takes precedence)
    VideoPlayerView()
} secondary: {
    // Secondary view
    CommentsListView()
}
.arrangementViewStyle(.split)

// Overlay arrangement (layers when flat, side-by-side when folded):
ArrangementView {
    MapView()
} secondary: {
    SearchResultsList()
}
.arrangementViewStyle(.overlay)
```

### Checklist
- [ ] Identify screens where a secondary view adds value
- [ ] Choose between `.split` and `.overlay` arrangement
- [ ] Ensure both views are independently scrollable
- [ ] Test behavior when closing device (secondary should hide gracefully)
- [ ] Handle state in both views during transitions

---

## 4. Grid Column Adaptation

### What PM Said
> "Photo grid must use even columns to avoid fold bisection."

### What Engineering Needs to Do

```swift
// SwiftUI: Use adaptive grid with minimum item size
LazyVGrid(columns: [
    GridItem(.adaptive(minimum: 150))  // System calculates column count
], spacing: 8) {
    ForEach(items) { item in
        ItemCell(item: item)
    }
}

// To FORCE even columns, calculate based on available width:
let columnCount = max(2, Int(availableWidth / idealItemWidth))
let evenColumnCount = columnCount % 2 == 0 ? columnCount : columnCount - 1
let columns = Array(repeating: GridItem(.flexible()), count: evenColumnCount)
```

### Checklist
- [ ] Audit all grid/collection views in the app
- [ ] Replace fixed column counts with adaptive or calculated even counts
- [ ] Test grid at all display widths (outer compact, inner regular)
- [ ] Verify grid appearance when device is partially folded
- [ ] Ensure grid items maintain proportional sizes

---

## 5. State Persistence Through Fold/Unfold

### What PM Said
> "User must not lose their place when opening/closing the device."

### What Engineering Needs to Do

Opening/closing the device triggers a **size class change** (compact ↔ regular).
This is equivalent to a device rotation. The app must handle this gracefully.

```swift
// SwiftUI: State is automatically preserved if using @State, @StateObject
// VERIFY: No state resets in .onChange(of: horizontalSizeClass)

// UIKit: Implement state restoration
override func encodeRestorableState(with coder: NSCoder) {
    super.encodeRestorableState(with: coder)
    coder.encode(scrollOffset, forKey: "scrollOffset")
    coder.encode(selectedItemID, forKey: "selectedItemID")
}

override func decodeRestorableState(with coder: NSCoder) {
    super.decodeRestorableState(with: coder)
    scrollOffset = coder.decodeFloat(forKey: "scrollOffset")
    selectedItemID = coder.decodeObject(forKey: "selectedItemID") as? String
}
```

### Critical Test Scenarios
- [ ] Open device while scrolled halfway through a list → position preserved
- [ ] Open device while typing in a form → text input retained
- [ ] Open device while playing media → playback continues uninterrupted
- [ ] Open device while a modal/sheet is presented → modal state preserved
- [ ] Close device while in split view → collapses to correct single pane

---

## 6. Safe Area & Fold Region Handling

### What PM Said
> "Content must avoid the fold area and camera regions."

### What Engineering Needs to Do

```swift
// SwiftUI: Safe areas are automatic IF using standard layouts.
// For custom views, read safe area:
GeometryReader { geometry in
    let safeArea = geometry.safeAreaInsets
    // safeArea includes fold region when partially open
    MyCustomView()
        .padding(safeArea)
}

// UIKit: Use safeAreaInsets
override func viewSafeAreaInsetsDidChange() {
    super.viewSafeAreaInsetsDidChange()
    // Relayout content to respect new safe areas
    // (fold region creates additional insets on inner display)
}
```

### Checklist
- [ ] Remove all hardcoded padding/margin values (replace with safe area)
- [ ] Verify no content draws behind the fold region
- [ ] Test with Dynamic Island on outer display
- [ ] Verify custom drawing (Core Graphics, Metal) respects safe areas

---

## 7. Simulator Testing Setup

### Running on iPhone Duo Simulator
```bash
# Open Xcode and select iPhone Duo simulator from the device list
# Or via command line:
xcrun simctl list devices | grep "iPhone Duo"
xcrun simctl boot "iPhone Duo"
```

### Key Simulator Features to Test
1. **Toggle fold state**: Use the simulator controls to open/close/partially fold
2. **Rotate**: Test all orientations in both open and closed states
3. **Multi-window**: Test your app in Split View with another app
4. **Performance**: Profile with Instruments → ensure no frame drops during
   fold/unfold animations

### Recommended Test Matrix
| Pose | Orientation | What to Check |
|------|------------|---------------|
| Closed | Portrait | Vertical rail, compact layout, touch targets |
| Closed | Landscape | Horizontal layout, rail position |
| Open Flat | Portrait | Split view, content hierarchy, grid columns |
| Open Flat | Landscape | Full width behavior, max-width constraints |
| Partially Folded | Book mode | Fold avoidance, content split, grid even columns |
| Partially Folded | Laptop mode | Top/bottom content split, keyboard behavior |

---

## API Quick Reference

| Task | SwiftUI | UIKit |
|------|---------|-------|
| Split View | `NavigationSplitView` | `UISplitViewController` |
| Arrangement View | `ArrangementView` | `UIArrangementViewController` |
| Toolbar Priority | `.visibilityPriority(.high / .automatic / .low)` | `UIBarButtonItem.visibilityPriority` (`.high / .standard / .low`) |
| Overflow Menu | `ToolbarOverflowMenu` | `additionalOverflowItems` |
| Tab Bar | `TabView` (auto-adapts) | `UITabBarController` (auto-adapts) |
| Safe Areas | `GeometryReader.safeAreaInsets` | `view.safeAreaInsets` |
| Size Class | `@Environment(\.horizontalSizeClass)` | `traitCollection.horizontalSizeClass` |
| Fold Detection | Safe area insets change | `viewSafeAreaInsetsDidChange()` |

---

# iPhone Duo — Active Codebase Audit & Remediation Guide

> **Audience**: iOS Engineers (SwiftUI & UIKit primary) · Mobile Tech Leads · Cross-Platform Engineers
> **Goal**: Quickly scan an **active production codebase** to uncover iPhone Duo
> technical debt and apply clean, minimal-risk fixes across Native iOS and
> Hybrid/Cross-Platform modules.

---

## 1. Automated Codebase Scan (`scripts/duo_code_audit.py`)

Run the zero-dependency static scanner directly against your app repository:

```bash
# Scan an iOS / Hybrid repository and print a Markdown audit report
python3 scripts/duo_code_audit.py /path/to/your-ios-app

# Save report to a file (attach directly to a PR or feed into Dev Mode AI)
python3 scripts/duo_code_audit.py /path/to/your-ios-app --output duo-code-audit.md

# Machine-readable JSON output
python3 scripts/duo_code_audit.py /path/to/your-ios-app --format json

# CI gate: fail build if any 🔴 Breaking pattern is found
python3 scripts/duo_code_audit.py /path/to/your-ios-app --fail-on-breaking
```

### Recommended Sprint Workflow
1. Run `duo_code_audit.py` on your app repo (takes a few seconds).
2. Triage all `🔴 Breaking` findings into **Phase A** tickets immediately.
3. Paste top risky files (or the generated Markdown report) into AI with
   [`prompts/dev-pack.md`](../prompts/dev-pack.md) to generate targeted refactor PRs.

---

## 2. Native iOS Remediation Patterns (SwiftUI & UIKit)

### 2.1 `IOS-001` — Replace `UIScreen.main.bounds`
**Why it breaks**: `UIScreen.main.bounds` ignores Split View multitasking, size
class transitions, and dual-display window geometry.

```swift
// ❌ Bad
let cardWidth = UIScreen.main.bounds.width - 32

// ✅ SwiftUI: Use container-relative sizing or GeometryReader
CardView()
    .frame(maxWidth: 640)
    .padding(.horizontal, 16)

// ✅ UIKit: Use view.bounds / safeAreaLayoutGuide inside viewDidLayoutSubviews
let availableWidth = view.safeAreaLayoutGuide.layoutFrame.width
```

### 2.2 `IOS-002` / `IOS-010` — Unlock Portrait-Only Orientation
**Why it breaks**: Locking to `.portrait` blocks Duo's inner landscape, Laptop
mode, and Tent mode experiences.
- Update `Info.plist` (`UISupportedInterfaceOrientations`) to allow landscape
  orientations unless a screen has a verified hardware reason (e.g., portrait-only
  camera capture).
- Prefer per-ViewController orientation overrides only on narrow exceptions,
  never globally in `AppDelegate`.

### 2.3 `IOS-003` — Remove Hardcoded Screen-Scale Widths
**Why it breaks**: `.frame(width: 375)` leaves massive dead space on the inner
display or clips on compact outer widths.
- Replace fixed widths with `.frame(maxWidth: 600)` (for reading/forms) or
  fluid constraints pinned to `safeAreaLayoutGuide`.

### 2.4 `IOS-004` — Enforce Even Column Counts on Grids
**Why it breaks**: 3-column or 5-column grids get sliced down the middle by the
center hinge when partially folded.

```swift
// ❌ Bad: Fixed 3 columns (bisected by fold)
let columns = Array(repeating: GridItem(.flexible()), count: 3)

// ✅ Good: Compute even column count dynamically
func evenColumns(for width: CGFloat, minItemWidth: CGFloat = 160) -> [GridItem] {
    let raw = max(2, Int(width / minItemWidth))
    let even = raw.isMultiple(of: 2) ? raw : max(2, raw - 1)
    return Array(repeating: GridItem(.flexible(), spacing: 16), count: even)
}
```

### 2.5 `IOS-005` — Retire Custom Tab/Navigation Bars
- Custom `UIView` bottom bars do not transform into Duo's Vertical Side Rail.
- **Phase A**: Respect `view.safeAreaInsets` so custom chrome does not collide
  with the system side rail.
- **Phase B**: Migrate to native `TabView` / `UITabBarController` and native
  toolbars with explicit `visibilityPriority`.

### 2.6 `IOS-006` — Migrate Deprecated `NavigationView` → `NavigationSplitView`
- `NavigationView` has inconsistent collapse/expand behavior across Outer ↔ Inner.
- Migrate master-detail flows to `NavigationSplitView` (with a branded Detail
  placeholder) and linear flows to `NavigationStack`.

### 2.7 `IOS-007` — Scope `.ignoresSafeArea()` Explicitly
- Unscoped `.ignoresSafeArea()` lets interactive controls bleed under the
  Vertical Side Rail, Dynamic Island, or Fold Region.
- Restrict full-bleed backgrounds strictly to decorative layers:
  `.background(Color.surface.ignoresSafeArea())` — keep interactive content
  inside safe areas.

### 2.8 `IOS-008` — Replace Text-Only Tab & Toolbar Items
- Always pair tabs/toolbar buttons with SF Symbols (`Label("Home", systemImage: "house.fill")`)
  and set explicit `accessibilityLabel` so icon-only Vertical Side Rails stay
  clear and VoiceOver-compliant.

### 2.9 `IOS-009` — Prevent Biometric (Face ID) Re-Auth Loops on Fold/Unfold
- **Common trap in Finance/Enterprise apps**: Triggering `LAContext.evaluatePolicy`
  on scene/view layout changes causes Face ID to fire every time the user opens
  or closes iPhone Duo.
- **Fix**: Scope authentication to app foregrounding / session timeout (`scenePhase == .background`
  timestamp), **never** to `horizontalSizeClass` or `viewDidLayoutSubviews`.

---

## 3. Hybrid & Cross-Platform Support (WKWebView · React Native · Flutter)

Even in native-first iOS apps, specific features (Checkout, Help Center,
Promotions, Mini-apps) often rely on hybrid or cross-platform stacks:

### 3.1 `WKWebView` Embedded Screens
- Ensure HTML includes `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`.
- Use CSS `env(safe-area-inset-left/right/top/bottom)` and fluid layouts
  (`max-width: 680px; margin: 0 auto;`) instead of fixed `375px` containers.
- Confirm the native `WKWebView` controller does **not** reload the URL when
  `viewWillTransition(to:with:)` or `horizontalSizeClass` changes (preserves
  form/checkout state on fold/unfold).

### 3.2 React Native Modules
- Replace static `Dimensions.get('window')` with the reactive
  `useWindowDimensions()` hook so components re-render on Outer ↔ Inner switch.
- Avoid portrait orientation locks (`react-native-orientation-locker`).
- Wrap root views in `SafeAreaView` (`react-native-safe-area-context`) so native
  Duo rail & fold insets propagate cleanly.

### 3.3 Flutter Modules
- Use `MediaQuery.sizeOf(context)` + `LayoutBuilder` for adaptive breakpoints
  and `MediaQuery.displayFeaturesOf(context)` to detect hinge/fold bounds.
- Remove global `SystemChrome.setPreferredOrientations([DeviceOrientation.portraitUp])`.
- Preserve `PageStorageKey` / `RestorationMixin` state across display transitions.

---

## 4. Third-Party SDK Verification Checklist

When `duo_code_audit.py` flags third-party UI libraries (Maps, Video Players,
Custom Bottom Sheets, Custom Tab Bars, Auth SDKs):
1. Verify whether the SDK respects dynamic `safeAreaInsets` and window resizes.
2. Test opening/closing the Duo Simulator while the SDK's view is active.
3. Document upgrade or replacement plan in Section 4.2 of [`prd-template.md`](./prd-template.md).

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

# iPhone Duo — Analytics & Telemetry Tracking Plan

> **Audience**: Product Managers · Data Analysts · iOS & Cross-Platform Engineers
> **Goal**: Connect the KPIs in [`prd-template.md`](./prd-template.md) and
> [`screen-spec-template.md`](./screen-spec-template.md) directly to concrete,
> low-cardinality telemetry events so the team can measure Duo adoption, catch
> broken transitions, and optimize Vertical Side Rail priorities after launch.

---

## 1. Shared Session & Device Properties

Attach these lightweight properties to Duo analytics events (or register as
super-properties once per session / updated on display change):

| Property | Type | Allowed Values | Purpose |
|---|---|---|---|
| `is_duo_device` | `Bool` | `true` / `false` | Cohort segmentation (Duo vs standard iPhone/iPad) |
| `display_mode` | `String` | `outer` / `inner` | Measure actual time & conversion split across displays |
| `device_pose` | `String` | `closed` / `flat` / `book` / `laptop` / `tent` / `unknown` | Understand which poses users actually use per screen |
| `horizontal_size_class` | `String` | `compact` / `regular` | Correlate layout tier with engagement & bugs |
| `orientation` | `String` | `portrait` / `landscape` | Detect orientation-specific drop-offs |
| `is_multitasking_split` | `Bool` | `true` / `false` | Identify half-screen multitasking sessions |

> **Cardinality Guardrail**: Never emit raw pixel widths, hinge angle floats
> (e.g. `117.4°`), or free-form user text in event properties. Bucket poses into
> the fixed enum above.

---

## 2. Core Event Taxonomy

### 2.1 `duo_session_start`
Fired once when app enters foreground on an iPhone Duo.
- **Properties**: `initial_display` (`outer`/`inner`), `initial_pose`, `ios_version`, `app_version`
- **Answers**: *What % of sessions start closed (Outer) vs open (Inner)?*

### 2.2 `duo_screen_view`
Fired on screen appearance (or merged into your existing `screen_view` event by
adding the shared Duo properties above).
- **Properties**: `screen_name`, `display_mode`, `device_pose`, `layout_variant` (e.g., `single_pane`, `split_view`, `two_col_feed`, `arrangement_split`)
- **Answers**: *Which screens drive the most Inner Display usage? Where should we invest Phase B/C?*

### 2.3 `duo_display_transition` *(Critical — Phase A)*
Fired when the user switches between `outer` ↔ `inner` (or changes pose) while
active in the app. **Debounce by 400ms** so rapid half-open adjustments do not
spam events.
- **Properties**:
  - `screen_name`
  - `from_display` / `to_display` (`outer` / `inner`)
  - `from_pose` / `to_pose`
  - `had_unsaved_input` (`Bool`)
  - `media_was_playing` (`Bool`)
  - `transition_render_ms` (`Int`, bucketed or measured to first stable frame)
- **Answers**: *On which screens do users most frequently unfold the phone? Do users immediately bounce after a transition (sign of state loss or jank)?*

### 2.4 `duo_rail_interaction` *(Critical — UX Optimization)*
Fired when a user taps a tab or toolbar item in the Vertical Side Rail or opens
the system Overflow `⋯` menu.
- **Properties**:
  - `screen_name`
  - `action_id` (e.g., `tab_search`, `toolbar_compose`, `toolbar_filter`)
  - `control_type` (`tab` / `toolbar`)
  - `placement` (`visible_rail` / `overflow_menu`)
- **Decision Trigger**: If an action in `overflow_menu` accounts for **> 15–20%**
  of total taps on that screen, promote its `visibilityPriority` to `.high`
  (or `init(higherThan:)`) in the next sprint.

### 2.5 `duo_split_view_action` *(Phase B)*
Fired when users interact with a `NavigationSplitView` / `UISplitViewController`.
- **Properties**: `screen_name`, `action` (`list_select`, `detail_interact`, `collapse_to_outer`)
- **Answers**: *Does Split View increase items viewed per session or reduce time-to-task?*

### 2.6 `duo_arrangement_action` *(Phase B/C)*
Fired when a secondary pane in `ArrangementView` is shown, interacted with, or
dismissed (e.g., Video + Comments, Map + List).
- **Properties**: `screen_name`, `arrangement_type` (`split` / `overlay`), `action` (`shown`, `secondary_interacted`, `dismissed`)

### 2.7 `duo_layout_anomaly` *(Quality Guardrail)*
Programmatic health event fired on unexpected regressions during fold/unfold.
- **Properties**: `screen_name`, `anomaly_type` (`state_reset_detected`, `duplicate_api_fetch`, `biometric_reprompt`, `transition_frame_drop`)
- **Answers**: *Catch silent UX bugs in production before App Store reviews complain.*

---

## 3. Native Swift Instrumentation Interface (Reference Pattern)

Keep tracking behind a single lightweight service so SwiftUI views, UIKit
controllers, and hybrid bridges emit identical payloads:

```swift
enum DuoDisplayMode: String { case outer, inner }
enum DuoPose: String { case closed, flat, book, laptop, tent, unknown }
enum DuoRailPlacement: String { case visibleRail = "visible_rail", overflowMenu = "overflow_menu" }

protocol DuoTelemetryTracking {
    func trackDisplayTransition(
        screen: String,
        from: DuoDisplayMode,
        to: DuoDisplayMode,
        pose: DuoPose,
        renderMs: Int
    )
    func trackRailInteraction(
        screen: String,
        actionID: String,
        placement: DuoRailPlacement
    )
    func trackAnomaly(screen: String, type: String)
}
```

**Implementation Checklist for Dev**:
- [ ] Debounce `duo_display_transition` by `400ms` to absorb hinge jitter.
- [ ] Never run synchronous disk I/O or network flushes on the main thread during
      a fold/unfold transition (protects ≥ 60 FPS target).
- [ ] Pass `display_mode` and `device_pose` into hybrid `WKWebView` / React
      Native / Flutter bridges if those screens log their own screen views.

---

## 4. Dashboard KPIs & Rollout Guardrails

Map events directly to executive and sprint review dashboards:

| Dashboard Panel | Formula / Query | Healthy Target / Action Trigger |
|---|---|---|
| **Outer vs. Inner Split** | `% of duo_screen_view by display_mode` | Identifies top screens to prioritize for Phase B Split View |
| **Transition Retention** | `% of duo_display_transition NOT followed by app_background within 5s` | `< 85%` on a screen → inspect state loss / layout flash |
| **Rail Overflow Pressure** | `overflow_menu / total duo_rail_interaction per action_id` | `> 15%` for any action → raise `visibilityPriority` |
| **Split View Uplift (A/B)** | `Tasks completed per session` (Split Flag ON vs OFF) | Positive uplift with zero increase in crash rate |
| **Stability Guardrail** | Crash-free sessions & `duo_layout_anomaly` rate on Duo cohort | Must stay ≥ baseline iPhone crash-free rate (`≥ 99.8%`) |

---

## 5. Feature Flag & Gradual Rollout Plan

Wrap Phase B and Phase C layout upgrades behind remote flags:
- **Phase A (Launch-Ready fixes)**: Ship always-on (breaking layout fixes,
  safe areas, state persistence, icon-first vertical rail).
- **Phase B (`ff_duo_<screen>_split_view`, `ff_duo_<screen>_two_col`)**:
  Roll out `Internal (100%) → Beta (25%) → Production (10% → 50% → 100%)`
  monitoring Transition Retention and Crash-Free Rate at every gate.
- **Phase C (`ff_duo_<screen>_pose_ux`)**: Ship behind independent per-screen
  flags so a pose-specific regression can be disabled instantaneously without an
  App Store hotfix.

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
