//
//  DuoUIKitHelpers.swift
//  Apple-Duo-Design — Production UIKit Starter Kit
//
//  Drop-in UIKit helpers for teams migrating UIKit / Hybrid screens to iPhone Duo:
//  - Trait-driven adaptive base ViewController (zero UIScreen.main.bounds)
//  - Fold-safe EVEN-column UICollectionViewCompositionalLayout factory
//  - Vertical Side Rail UIBarButtonItem priority & accessibility helpers
//  - State restoration scaffold for Outer <-> Inner display transitions
//

import UIKit

// MARK: - 1. Adaptive Base ViewController (Reacts to Size Class & Fold Safe Areas)

open class DuoAdaptiveViewController: UIViewController {
    private var lastAppliedSizeClass: UIUserInterfaceSizeClass = .unspecified
    private var lastAppliedVerticalSizeClass: UIUserInterfaceSizeClass = .unspecified
    private var lastSafeAreaInsets: UIEdgeInsets = .zero

    open override func viewDidLoad() {
        super.viewDidLoad()
        registerForTraitChanges([UITraitHorizontalSizeClass.self, UITraitVerticalSizeClass.self]) { (self: Self, _) in
            self.applyDuoLayoutIfNeeded()
        }
    }

    open override func viewSafeAreaInsetsDidChange() {
        super.viewSafeAreaInsetsDidChange()
        guard view.safeAreaInsets != lastSafeAreaInsets else { return }
        lastSafeAreaInsets = view.safeAreaInsets
        duoSafeAreaDidChange(view.safeAreaInsets)
    }

    open override func viewWillAppear(_ animated: Bool) {
        super.viewWillAppear(animated)
        applyDuoLayoutIfNeeded()
    }

    private func applyDuoLayoutIfNeeded() {
        let currentHorizontal = traitCollection.horizontalSizeClass
        let currentVertical = traitCollection.verticalSizeClass
        let horizontalChanged = currentHorizontal != lastAppliedSizeClass
        let verticalChanged = currentVertical != lastAppliedVerticalSizeClass
        guard horizontalChanged || verticalChanged else { return }

        lastAppliedSizeClass = currentHorizontal
        lastAppliedVerticalSizeClass = currentVertical

        if horizontalChanged {
            duoSizeClassDidChange(to: currentHorizontal)
        }
        if verticalChanged {
            duoVerticalSizeClassDidChange(to: currentVertical)
        }
    }

    /// Override in subclasses to switch between compact (Outer) and regular (Inner) layouts
    /// WITHOUT resetting scroll offsets, form text, or triggering redundant API calls.
    open func duoSizeClassDidChange(to sizeClass: UIUserInterfaceSizeClass) {}

    /// Override to handle vertical size class changes (e.g., Closed Portrait <-> Closed Landscape Bar Compression).
    open func duoVerticalSizeClassDidChange(to sizeClass: UIUserInterfaceSizeClass) {}

    /// Override when custom views or sticky CTAs need to react to Fold Region / Side Rail / Inner Camera insets.
    open func duoSafeAreaDidChange(_ insets: UIEdgeInsets) {}
}

// MARK: - 2. Fold-Safe Even-Column Compositional Layout (Rule IOS-004)

public enum DuoCollectionLayoutFactory {
    /// Builds a UICollectionViewCompositionalLayout that ALWAYS resolves to an EVEN
    /// column count (2, 4, 6...) based on container width so the center hinge falls in a gutter.
    public static func makeEvenColumnGridLayout(
        minItemWidth: CGFloat = 165,
        estimatedHeight: CGFloat = 220
    ) -> UICollectionViewCompositionalLayout {
        UICollectionViewCompositionalLayout { _, environment in
            let isRegular = environment.traitCollection.horizontalSizeClass == .regular
            let margin: CGFloat = isRegular ? 24 : 16
            let spacing: CGFloat = isRegular ? 16 : 12
            let contentWidth = max(0, environment.container.effectiveContentSize.width - (margin * 2))

            let rawCols = max(2, Int((contentWidth + spacing) / (minItemWidth + spacing)))
            let evenCols = rawCols.isMultiple(of: 2) ? rawCols : max(2, rawCols - 1)

            let itemSize = NSCollectionLayoutSize(
                widthDimension: .fractionalWidth(1.0 / CGFloat(evenCols)),
                heightDimension: .estimated(estimatedHeight)
            )
            let item = NSCollectionLayoutItem(layoutSize: itemSize)

            let groupSize = NSCollectionLayoutSize(
                widthDimension: .fractionalWidth(1.0),
                heightDimension: .estimated(estimatedHeight)
            )
            let group = NSCollectionLayoutGroup.horizontal(
                layoutSize: groupSize,
                repeatingSubitem: item,
                count: evenCols
            )
            group.interItemSpacing = .fixed(spacing)

            let section = NSCollectionLayoutSection(group: group)
            section.interGroupSpacing = spacing
            section.contentInsets = NSDirectionalEdgeInsets(
                top: spacing,
                leading: margin,
                bottom: spacing,
                trailing: margin
            )
            return section
        }
    }
}

// MARK: - 3. Vertical Side Rail Bar Item Helpers (Icon-First + Accessibility)

/// Mirrors UIKit's iOS 27.1+ `UIBarButtonItemVisibilityPriority` tiers
/// (`.high`, `.standard`, `.low`) while remaining source-compatible on older SDKs.
public enum DuoRailVisibilityPriority: Sendable {
    case high
    case standard
    case low
}

public extension UIBarButtonItem {
    /// Creates an icon-first bar button item ready for Duo's Vertical Side Rail.
    /// Guarantees a clear VoiceOver label even when visual text is hidden.
    static func duoRailItem(
        systemImage: String,
        accessibilityLabel: String,
        priority: DuoRailVisibilityPriority = .standard,
        action: UIAction
    ) -> UIBarButtonItem {
        let item = UIBarButtonItem(
            title: nil,
            image: UIImage(systemName: systemImage),
            primaryAction: action,
            menu: nil
        )
        item.accessibilityLabel = accessibilityLabel
        // On Xcode 27 / iOS 27.1+ SDK, apply native priority:
        // if #available(iOS 27.1, *) {
        //     switch priority {
        //     case .high: item.visibilityPriority = .high
        //     case .standard: item.visibilityPriority = .standard
        //     case .low: item.visibilityPriority = .low
        //     }
        // }
        _ = priority
        return item
    }
}

// MARK: - 4. Double-Column Split View Builder & State Restoration Scaffold

public enum DuoSplitControllerFactory {
    public static func makeDoubleColumn(
        primary: UIViewController,
        secondary: UIViewController,
        compactFallback: UIViewController? = nil
    ) -> UISplitViewController {
        let split = UISplitViewController(style: .doubleColumn)
        split.preferredDisplayMode = .oneBesideSecondary
        split.preferredSplitBehavior = .tile
        split.minimumPrimaryColumnWidth = 280
        split.maximumPrimaryColumnWidth = 360
        split.setViewController(primary, for: .primary)
        split.setViewController(secondary, for: .secondary)
        if let compactFallback {
            split.setViewController(compactFallback, for: .compact)
        }
        return split
    }
}

/// Drop-in state persistence contract for UIKit view controllers holding scroll/selection state.
public protocol DuoStateRestorable: AnyObject {
    var duoScrollOffsetY: CGFloat { get set }
    var duoSelectedIdentifier: String? { get set }
}

public extension DuoStateRestorable {
    func encodeDuoState(with coder: NSCoder) {
        coder.encode(Double(duoScrollOffsetY), forKey: "duo_scroll_offset_y")
        coder.encode(duoSelectedIdentifier, forKey: "duo_selected_id")
    }

    func decodeDuoState(with coder: NSCoder) {
        duoScrollOffsetY = CGFloat(coder.decodeDouble(forKey: "duo_scroll_offset_y"))
        duoSelectedIdentifier = coder.decodeObject(of: NSString.self, forKey: "duo_selected_id") as String?
    }
}
