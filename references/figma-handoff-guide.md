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
