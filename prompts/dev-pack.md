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
| **Triad Mode** *(Default for screen redesign)* | Team kickoff, screen-by-screen redesign, cross-functional alignment | `screen-spec-template.md`, `hig-summary.md`, `visual-patterns.md`, `app-category-guide.md` | **Unified Screen Transformation Spec** (Prod + Design + Dev + QA in one doc) |
| **PM Mode** | App audit, PRD, prioritization, user stories, roadmap, stakeholder pitch | `app-category-guide.md`, `pm-checklist.md`, `audit-report-template.md`, `prd-template.md`, `user-stories-catalog.md`, `competitive-analysis.md` | Audit Report, Draft PRD, MoSCoW Stories, Phasing Roadmap |
| **Design Mode** | Figma review, 5-pose layout design, Vertical Side Rail / iconography, motion/transitions | `hig-summary.md`, `visual-patterns.md`, `screen-spec-template.md`, `app-category-guide.md` | 5-Pose Layout Spec, Vertical Rail Priority Map, Figma Handoff & Review Findings |
| **Dev Mode** *(Active coding)* | Codebase audit, PR review, SwiftUI/UIKit migration, state restoration, hybrid/cross-platform bridging | `engineering-handoff.md`, `screen-spec-template.md`, `hig-summary.md`, `qa-testing-guide.md` | Code Audit Report, Migration Plan, PR Review Notes, State & Telemetry Contract |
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
1. Audit screenshots/Figma frames for:
   - **Outer Display first**: 3-second tasks, one-handed thumb reach, Dynamic Island space.
   - **Vertical Side Rail**: icon-only clarity (no text-dependent labels), top-to-bottom priority order, overflow `⋯` discipline, Bar Compression choice, FAB / Sticky CTA clearance.
   - **Inner Display & Fold**: Split View + Detail placeholder state, even-column grids (2/4/6), reading max-width (600–680pt), fold-zone avoidance, Laptop/Book/Tent suitability.
2. Output visual Before → After mapping ([Visual Patterns](./references/visual-patterns.md)) + Section 2 of [Screen Spec Template](./references/screen-spec-template.md).

### Track 4: Dev & QA Active-Coding Workflow
1. **Codebase / PR Audit**: Inspect code for Duo anti-patterns (fixed frames, `UIScreen.main.bounds`, orientation locks, custom bars, odd grids, unsafe `.ignoresSafeArea()`, missing state persistence, biometric re-auth loops on resize).
2. **Implementation Guidance**: Provide concrete **SwiftUI** and **UIKit** code changes using [Engineering Handoff](./references/engineering-handoff.md). When hybrid/cross-platform code (WKWebView, React Native, Flutter) is involved, call out bridge/layout constraints explicitly.
3. **Verification Plan**: Generate screen-targeted test cases from [QA Testing Guide](./references/qa-testing-guide.md), prioritizing Outer ↔ Inner state transitions, 10× rapid fold/unfold stress tests, VoiceOver rail order, Dynamic Type, and Reduced Motion.

---

## Key Principles

1. **User-first & Outer-first**: Every change must improve real UX, not just pass a checklist — and remember users spend the majority of time on the compact outer display.
2. **Triad-aligned outputs**: Frame PM outputs around user value & KPIs, Design outputs around poses/hierarchy/rail ergonomics, and Dev/QA outputs around concrete APIs, state contracts, and verifiable test cases.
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
| [Visual Patterns](./references/visual-patterns.md) | **PM · Design** | Before → After layout transformation diagrams across all poses |
| [App Category Guide](./references/app-category-guide.md) | **PM · Design** | Pre-built conversion profiles across 8 app verticals |
| [PM Checklist](./references/pm-checklist.md) | **PM · QA** | 30+ audit items across 6 categories with scoring summary |
| [Audit Report Template](./references/audit-report-template.md) | **PM · Lead** | Standardized Phase 1 output format and 🔴/🟡/🟢 severity rules |
| [PRD Template](./references/prd-template.md) | **PM** | 8-section PRD with `[AUTO]` / `[PM]` markers, KPIs, and phasing |
| [User Stories Catalog](./references/user-stories-catalog.md) | **PM · Dev · QA** | 16 pre-built user stories with acceptance criteria + app-type matrix |
| [Competitive Analysis](./references/competitive-analysis.md) | **PM · Design** | Comparison with Samsung Fold, Pixel Fold, iPad & real case studies |
| [Engineering Handoff](./references/engineering-handoff.md) | **Dev** | SwiftUI & UIKit API patterns, code examples, and simulator setup |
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
// Ensure tab items use Label with SF Symbols:
TabView {
    HomeView()
        .tabItem {
            Label("Home", systemImage: "house.fill")
        }
    SearchView()
        .tabItem {
            Label("Search", systemImage: "magnifyingglass")
        }
}
// ✅ SF Symbols will display correctly in vertical rail
// ❌ Avoid text-only labels — they truncate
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
// SwiftUI: Set visibility priority for toolbar items
.toolbar {
    ToolbarItem(placement: .primaryAction) {
        Button("Compose", systemImage: "square.and.pencil") { }
    }
    ToolbarItem(placement: .secondaryAction) {
        Button("Filter", systemImage: "line.3.horizontal.decrease") { }
    }
}
// primaryAction = always visible in rail
// secondaryAction = may overflow to ⋯ menu
```

```swift
// UIKit: Set visibility priority
let composeButton = UIBarButtonItem(/* ... */)
composeButton.visibilityPriority = .required  // Always visible
let filterButton = UIBarButtonItem(/* ... */)
filterButton.visibilityPriority = .optional   // May overflow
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
// ArrangementView is new in iOS 26 for iPhone Duo
ArrangementView(.split) {
    // Primary view (takes priority)
    VideoPlayerView()
} secondary: {
    // Secondary view
    CommentsListView()
}

// Overlay arrangement (layers when flat, side-by-side when folded):
ArrangementView(.overlay) {
    MapView()
} secondary: {
    SearchResultsList()
}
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
| Toolbar Priority | `.toolbar { ToolbarItem(placement:) }` | `UIBarButtonItem.visibilityPriority` |
| Overflow Menu | `ToolbarOverflowMenu` | `additionalOverflowItems` |
| Tab Bar | `TabView` (auto-adapts) | `UITabBarController` (auto-adapts) |
| Safe Areas | `GeometryReader.safeAreaInsets` | `view.safeAreaInsets` |
| Size Class | `@Environment(\.horizontalSizeClass)` | `traitCollection.horizontalSizeClass` |
| Fold Detection | Safe area insets change | `viewSafeAreaInsetsDidChange()` |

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
| 4 | `[e.g., Filter / Sort]` | Secondary | `line.3.horizontal.decrease` | `optional` | Allowed to overflow into `⋯` |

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
| **Secondary / Overlay** | `[e.g., Custom Bottom Sheet]` | `[e.g., ArrangementView(.overlay) / UISheetPresentationController]` | `[Respect fold safe area]` |

### 3.2 Stack-Specific Implementation Notes
*(Keep the section relevant to this screen's stack; mark others N/A)*

- **SwiftUI (Primary)**:
  - Size class & safe area hooks: `@Environment(\.horizontalSizeClass)`, `GeometryReader.safeAreaInsets`
  - Toolbar priority: `.toolbar { ToolbarItem(placement: .primaryAction) ... }`
  - Xcode Preview coverage: Add `#Preview` presets for Outer Compact, Inner Regular, and Folded states
- **UIKit (Primary / Legacy)**:
  - Trait observation: `registerForTraitChanges([UITraitHorizontalSizeClass.self])` + `viewSafeAreaInsetsDidChange()`
  - Visibility priority: `UIBarButtonItem.visibilityPriority = .required / .optional`
  - Remove `UIScreen.main.bounds` → use `view.bounds` / `windowScene.screen` / `safeAreaLayoutGuide`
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
- [ ] `duo_screen_view` — properties: `screen_name`, `display_mode` (`outer` / `inner`), `pose` (`closed` / `flat` / `book` / `laptop` / `tent`), `orientation`
- [ ] `duo_transition` — properties: `screen_name`, `from_display`, `to_display`, `duration_ms`
- [ ] `duo_rail_overflow_tap` — properties: `screen_name`, `action_id`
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
- Xcode with iPhone Duo Simulator (iOS 26+)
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
