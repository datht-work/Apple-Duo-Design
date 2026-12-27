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
