//
//  DuoAdaptiveKit.swift
//  Apple-Duo-Design — Production SwiftUI Starter Kit
//
//  Drop-in SwiftUI tokens, fold-safe even-column grid, reading max-width
//  container, anti-loop biometric session guard (@Observable), and Multi-Pose
//  #Preview helper for iOS 27.1+ (Xcode 27 / Swift 6).
//  Aligned with: references/design-system-guide.md & references/code-audit-guide.md
//

import LocalAuthentication
import Observation
import SwiftUI

// MARK: - 1. Shared Adaptive Design Tokens (Matches Figma "Duo Layout" Variables)

public enum DuoDesignTokens {
    public static let compactMargin: CGFloat = 16
    public static let regularMargin: CGFloat = 24
    public static let compactGridGutter: CGFloat = 12
    public static let regularGridGutter: CGFloat = 16
    public static let readingMaxWidth: CGFloat = 640
    public static let formMaxWidth: CGFloat = 560
    public static let splitSidebarMinWidth: CGFloat = 280
    public static let splitSidebarIdealWidth: CGFloat = 320
    public static let splitSidebarMaxWidth: CGFloat = 360
    public static let minTouchTarget: CGFloat = 44
}

// MARK: - 2. Adaptive Reading / Form Container (Prevents Full-Width Stretching)

public struct DuoReadingContainer<Content: View>: View {
    @Environment(\.horizontalSizeClass) private var horizontalSizeClass
    private let maxWidth: CGFloat
    private let content: Content

    public init(
        maxWidth: CGFloat = DuoDesignTokens.readingMaxWidth,
        @ViewBuilder content: () -> Content
    ) {
        self.maxWidth = maxWidth
        self.content = content()
    }

    public var body: some View {
        let margin = horizontalSizeClass == .regular
            ? DuoDesignTokens.regularMargin
            : DuoDesignTokens.compactMargin

        content
            .frame(maxWidth: horizontalSizeClass == .regular ? maxWidth : .infinity)
            .padding(.horizontal, margin)
            .frame(maxWidth: .infinity, alignment: .center)
    }
}

// MARK: - 3. Fold-Safe Even-Column Grid (Prevents Fold Bisection — Rule IOS-004)

public struct DuoEvenColumnGrid<Data: RandomAccessCollection, Content: View>: View
where Data.Element: Identifiable {
    @Environment(\.horizontalSizeClass) private var horizontalSizeClass
    private let items: Data
    private let minItemWidth: CGFloat
    private let content: (Data.Element) -> Content

    public init(
        _ items: Data,
        minItemWidth: CGFloat = 165,
        @ViewBuilder content: @escaping (Data.Element) -> Content
    ) {
        self.items = items
        self.minItemWidth = minItemWidth
        self.content = content
    }

    public var body: some View {
        let spacing = horizontalSizeClass == .regular
            ? DuoDesignTokens.regularGridGutter
            : DuoDesignTokens.compactGridGutter
        let margin = horizontalSizeClass == .regular
            ? DuoDesignTokens.regularMargin
            : DuoDesignTokens.compactMargin

        GeometryReader { proxy in
            let contentWidth = max(0, proxy.size.width - (margin * 2))
            let columns = Self.evenColumns(
                for: contentWidth,
                minItemWidth: minItemWidth,
                spacing: spacing
            )
            ScrollView {
                LazyVGrid(columns: columns, spacing: spacing) {
                    ForEach(items) { item in
                        content(item)
                    }
                }
                .padding(.horizontal, margin)
            }
        }
    }

    /// Computes a guaranteed EVEN column count (2, 4, 6...) so the center hinge
    /// always lands in a gutter rather than slicing a card in half.
    public static func evenColumns(
        for availableWidth: CGFloat,
        minItemWidth: CGFloat,
        spacing: CGFloat
    ) -> [GridItem] {
        guard availableWidth > 0 else {
            return Array(repeating: GridItem(.flexible(), spacing: spacing), count: 2)
        }
        let raw = max(2, Int((availableWidth + spacing) / (minItemWidth + spacing)))
        let evenCount = raw.isMultiple(of: 2) ? raw : max(2, raw - 1)
        return Array(repeating: GridItem(.flexible(), spacing: spacing), count: evenCount)
    }
}

// MARK: - 4. Split View with Branded Detail Placeholder (Preserves Selection Across Fold)

public struct DuoMasterDetailShell<Item: Identifiable & Hashable, Row: View, Detail: View>: View {
    private let title: String
    private let items: [Item]
    @Binding private var selection: Item.ID?
    private let emptyTitle: String
    private let emptySystemImage: String
    private let rowContent: (Item) -> Row
    private let detailContent: (Item) -> Detail

    public init(
        title: String,
        items: [Item],
        selection: Binding<Item.ID?>,
        emptyTitle: String = "Select an item",
        emptySystemImage: String = "rectangle.split.2x1",
        @ViewBuilder row: @escaping (Item) -> Row,
        @ViewBuilder detail: @escaping (Item) -> Detail
    ) {
        self.title = title
        self.items = items
        self._selection = selection
        self.emptyTitle = emptyTitle
        self.emptySystemImage = emptySystemImage
        self.rowContent = row
        self.detailContent = detail
    }

    public var body: some View {
        NavigationSplitView {
            List(items, selection: $selection) { item in
                rowContent(item)
                    .tag(item.id)
            }
            .navigationTitle(title)
            .navigationSplitViewColumnWidth(
                min: DuoDesignTokens.splitSidebarMinWidth,
                ideal: DuoDesignTokens.splitSidebarIdealWidth,
                max: DuoDesignTokens.splitSidebarMaxWidth
            )
        } detail: {
            if let selectedID = selection,
               let selectedItem = items.first(where: { $0.id == selectedID }) {
                detailContent(selectedItem)
            } else {
                ContentUnavailableView(
                    emptyTitle,
                    systemImage: emptySystemImage,
                    description: Text("Choose an item from the list to inspect its details.")
                )
            }
        }
        .navigationSplitViewStyle(.balanced)
    }
}

// MARK: - 5. Anti-Loop Biometric Session Guard (Rule IOS-009)

/// Prevents Face ID / Touch ID from re-triggering on Outer <-> Inner display resize.
/// Lock state is scoped STRICTLY to background timeout, never horizontalSizeClass.
@Observable
@MainActor
public final class DuoBiometricSessionGate {
    public private(set) var isLocked = false
    private var backgroundedAt: Date?
    private let lockTimeoutSeconds: TimeInterval

    public init(lockTimeoutSeconds: TimeInterval = 60) {
        self.lockTimeoutSeconds = lockTimeoutSeconds
    }

    public func handleScenePhaseChange(_ phase: ScenePhase) {
        switch phase {
        case .background:
            backgroundedAt = Date()
        case .active:
            if let last = backgroundedAt, Date().timeIntervalSince(last) >= lockTimeoutSeconds {
                isLocked = true
            }
            backgroundedAt = nil
        case .inactive:
            // Do NOT lock on .inactive — fold/unfold transitions briefly pass through .inactive.
            break
        @unknown default:
            break
        }
    }

    public func unlock(reason: String = "Unlock your account") async -> Bool {
        let context = LAContext()
        var error: NSError?
        guard context.canEvaluatePolicy(.deviceOwnerAuthentication, error: &error) else {
            return false
        }
        do {
            let success = try await context.evaluatePolicy(.deviceOwnerAuthentication, localizedReason: reason) // duo-audit-ignore (scoped to background timeout)
            if success { isLocked = false }
            return success
        } catch {
            return false
        }
    }
}

// MARK: - 6. Multi-Pose Xcode #Preview Harness

#if DEBUG
public struct DuoPosePreview<Content: View>: View {
    public enum Preset {
        case outerCompact
        case innerRegularFlat
        case innerBookFolded
    }

    private let preset: Preset
    private let content: Content

    public init(_ preset: Preset, @ViewBuilder content: () -> Content) {
        self.preset = preset
        self.content = content()
    }

    public var body: some View {
        switch preset {
        case .outerCompact:
            content
                .frame(width: 375, height: 760) // duo-audit-ignore (Xcode preview canvas)
                .environment(\.horizontalSizeClass, .compact)
        case .innerRegularFlat:
            content
                .frame(width: 740, height: 760) // duo-audit-ignore (Xcode preview canvas)
                .environment(\.horizontalSizeClass, .regular)
        case .innerBookFolded:
            ZStack {
                content
                    .frame(width: 740, height: 760) // duo-audit-ignore (Xcode preview canvas)
                    .environment(\.horizontalSizeClass, .regular)
                Rectangle()
                    .fill(Color.red.opacity(0.18))
                    .frame(width: 28, height: 760)
                    .overlay(Text("FOLD").font(.caption2).bold().foregroundStyle(.red))
                    .allowsHitTesting(false)
            }
        }
    }
}

private struct _DemoItem: Identifiable, Hashable {
    let id: Int
    let title: String
}

#Preview("Outer Compact (Closed)") {
    DuoPosePreview(.outerCompact) {
        DuoEvenColumnGrid((1...6).map { _DemoItem(id: $0, title: "Item \($0)") }) { item in
            RoundedRectangle(cornerRadius: 12)
                .fill(.blue.opacity(0.15))
                .frame(height: 110)
                .overlay(Text(item.title).font(.headline))
        }
    }
}

#Preview("Inner Book Mode (Fold Overlay)") {
    DuoPosePreview(.innerBookFolded) {
        DuoEvenColumnGrid((1...8).map { _DemoItem(id: $0, title: "Item \($0)") }) { item in
            RoundedRectangle(cornerRadius: 12)
                .fill(.blue.opacity(0.15))
                .frame(height: 110)
                .overlay(Text(item.title).font(.headline))
        }
    }
}
#endif
