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
