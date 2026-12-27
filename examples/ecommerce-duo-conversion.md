# End-to-End Worked Example: Converting "ShopFlow iOS" to iPhone Duo

> **Purpose**: Complete Triad walkthrough showing how **Product, Design,
> Engineering, and QA** execute an iPhone Duo conversion on an active production
> app (**Native SwiftUI + UIKit** with a legacy **WKWebView** checkout screen).
> Use this as a 15-minute team onboarding guide and a few-shot reference for AI prompts.

---

## 0. App Context
- **App**: `ShopFlow` (E-Commerce / Shopping)
- **Active Stack**: SwiftUI (Home, Product Detail), UIKit (Catalog `UICollectionView`), `WKWebView` (Promo Checkout)
- **Current State**: Team is already coding on iOS 27.1+ (Xcode 27) SDK; wants to ship **Phase A** cleanly on Duo Day 1 and **Phase B** Split View 1 sprint later.

---

## 1. Phase 1 App Audit Summary (Product + Code Scan)

### Visual Audit + `duo_code_audit.py` Combined Findings
Running `python3 scripts/duo_code_audit.py ../ShopFlow-iOS` alongside screenshot review surfaced:

| Source | Area | Finding | Severity | Phase |
|---|---|---|---|---|
| Visual + `IOS-004` | Home & Catalog Grid | Fixed 3-column grid on wide screens → center column sliced in half in Book Mode | 🔴 Breaking | Phase A |
| Visual + `IOS-005` | Main Navigation | Custom 5-tab bottom bar with long text labels ("Flash Sale", "Categories") | 🔴 Breaking | Phase A |
| `IOS-001` + `IOS-003` | Product Detail | `UIScreen.main.bounds.width` hardcoded for image carousel + sticky CTA bar spans fold | 🔴 Breaking | Phase A |
| `IOS-010` | `Info.plist` | App globally locked to Portrait only | 🔴 Breaking | Phase A |
| `WEB-001` | Promo Checkout (`WKWebView`) | Missing `viewport-fit=cover` + WebView reloads URL on `viewWillTransition` (loses coupon input!) | 🔴 Breaking | Phase A |
| Visual | Product Detail | Vertical image stack leaves huge whitespace on inner display (ideal for Split View) | 🟡 Suboptimal | Phase B |
| `IOS-006` | Order History | Uses deprecated `NavigationView` instead of `NavigationSplitView` | 🟡 Suboptimal | Phase B |

**Readiness Rating**: 🔴 **Major Rework** (`5` 🔴 Breaking, `2` 🟡 Suboptimal) → Fix all 5 🔴 Breaking items in Phase A before enabling Duo optimization marketing.

---

## 2. Unified Screen Transformation Spec: `Product Detail`

*(Filled directly from [`screen-spec-template.md`](../references/screen-spec-template.md))*

| Field | Value |
|---|---|
| **Screen / Flow** | `ProductDetailView` |
| **Category / Phase** | E-Commerce · Phase A (Safe layout & Sticky CTA) → Phase B (Image + Info Split) |
| **UI Stack** | SwiftUI (`NavigationSplitView` / `ArrangementView`) |

### 2.1 Product (PM)
- **Outer 3-Second Job**: Glance at hero photo, price, rating, and tap **Add to Cart** with one thumb.
- **Inner Expansion Value**: View high-res gallery on the left while reading specs, sizing, and customer reviews simultaneously on the right (eliminates up/down scrolling).
- **Feature Flag**: `ff_duo_pdp_split_layout` (Phase B rollout: Internal → 25% Beta → 100% GA).
- **Primary KPI**: `+8%` Add-to-Cart conversion on inner display sessions; `0` state resets on fold/unfold.

### 2.2 Design (UX / UI)
- **5-Pose Behavior**:
  - **Closed (Outer Portrait)**: Single column; gallery (`1:1`), details below, Sticky CTA anchored beside Vertical Side Rail safe area.
  - **Open Flat (Inner)**: 2-column split — Left: swipeable Product Gallery (`48%`); Right: Title, Rating, Price, Reviews + Sticky CTA pinned strictly inside the right pane (`52%`).
  - **Book Mode (~120°)**: Center fold acts as clean gutter separating Gallery (left panel) and Details/CTA (right panel). Zero interactive controls cross the hinge.
  - **Laptop Mode (~90°)**: Top half shows Gallery/Video review; bottom half shows variant picker + Buy CTA.
  - **Tent Mode**: N/A (system default).
- **Vertical Side Rail Priority** (`ToolbarItemVisibilityPriority` / `UIBarButtonItemVisibilityPriority`):
  1. `←` Back (system navigation)
  2. `cart.badge.plus` Cart (`.high` — badge shows item count, `accessibilityLabel: "Cart, 2 items"`)
  3. `heart` Wishlist (`.standard` / `.automatic`)
  4. `square.and.arrow.up` Share & `flag` Report (`.low` → overflows into `⋯` first)
- **Bar Compression**: Task-focused (keep primary Cart/Wishlist actions visible; minimize Tab Bar).
- **Figma Annotations**: `[LAYOUT: Split 48/52 on Inner]`, `[FOLD: Sticky CTA inside Right Pane only]`, `[STATE: Persist selected SKU variant + gallery index]`.

### 2.3 Engineering (Dev)
- **Starter Kit Reuse**:
  - Adopt `DuoDesignTokens` and `DuoEvenColumnGrid` from [`templates/ios/DuoAdaptiveKit.swift`](../templates/ios/DuoAdaptiveKit.swift) for the Related Products grid.
  - Replace `UIScreen.main.bounds.width` in `GalleryCarousel` with `GeometryReader` / `.containerRelativeFrame(.horizontal)`.
- **State Persistence Contract**:
  - `selectedVariantID` & `selectedGalleryIndex` stored in an `@Observable` ViewModel / `@SceneStorage` — verified NOT reset when `horizontalSizeClass` toggles.
  - `WKWebView` Checkout controller caches the web view instance across trait changes instead of calling `load(request)` inside `viewDidLayoutSubviews`.
- **Telemetry Instrumented** (per [`analytics-tracking-plan.md`](../references/analytics-tracking-plan.md)):
  - `duo_screen_view` (`screen_name: "product_detail"`, `layout_variant: "split_pdp" | "stacked_pdp"`)
  - `duo_display_transition` (400ms debounce, tracks `selected_variant_preserved: true`)
  - `duo_rail_interaction` (tracks `cart`, `wishlist`, `share` visible vs overflow taps)

---

## 3. Backlog Export & Sprint Plan

Exported directly via:
```bash
python3 scripts/export_backlog.py --app-type ecommerce --format jira --output shopflow-duo-jira.csv
```

| Phase | Sprint | Scope | Owners |
|---|---|---|---|
| **Phase A: Launch-Ready** | Sprint 1 | Unlock portrait lock (`Info.plist`), switch Catalog `UICollectionView` to `DuoCollectionLayoutFactory.makeEvenColumnGridLayout()`, migrate 5-tab bar to native `TabView` with SF Symbols, fix `WKWebView` checkout reload & `viewport-fit=cover`, fix sticky CTA safe-area collision | iOS Eng + Design + QA |
| **Phase B: Fast-Follow** | Sprint 2 | Ship `ProductDetailView` 2-pane split behind `ff_duo_pdp_split_layout`, migrate Order History to `DuoMasterDetailShell`, enable Duo Telemetry dashboard | PM + Design + iOS Eng |
| **Phase C: Delight** | Next Qtr | Laptop Mode visual try-on / size guide comparison + Dynamic Island live order tracking on outer display | Full Triad |

---

## 4. QA Sign-Off Highlights

- Automated [`DuoTransitionUITests.swift`](../templates/tests/DuoTransitionUITests.swift) passing on CI:
  - Selected SKU size ("L / Midnight") and checkout coupon code survive Outer → Inner → Outer transitions.
  - 10× rapid fold/unfold stress test completes at `≥ 60 FPS` with `< 6%` memory delta.
  - VoiceOver reads Vertical Side Rail top-to-bottom (`Back → Cart, 2 items → Wishlist → More`) and all targets measure `≥ 44×44pt`.
- `python3 scripts/duo_code_audit.py ../ShopFlow-iOS --fail-on-breaking` returns **`0` 🔴 Breaking findings** (exit code `0`).
