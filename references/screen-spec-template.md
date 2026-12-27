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
