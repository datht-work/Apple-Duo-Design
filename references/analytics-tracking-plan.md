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
