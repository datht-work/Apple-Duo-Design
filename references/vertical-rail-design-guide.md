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
