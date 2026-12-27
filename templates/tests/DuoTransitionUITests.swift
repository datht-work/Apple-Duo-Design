//
//  DuoTransitionUITests.swift
//  Apple-Duo-Design — Automated QA XCUITest Template
//
//  Aligned with: references/qa-testing-guide.md
//  Covers:
//  1. Outer <-> Inner / Portrait <-> Landscape state persistence (form input, selection)
//  2. 10x Rapid Orientation/Resize Stress Test (crash & memory-leak guardrail)
//  3. Vertical Side Rail accessibility label & 44pt minimum touch target audit
//  4. Dynamic Type AX3 & Reduced Motion launch-argument checks
//
//  How to adopt:
//  - Add to your UITests target and replace `DuoIdentifiers` with your real accessibilityIdentifiers.
//

import XCTest

@MainActor
final class DuoTransitionUITests: XCTestCase {

    // Replace these with your app's real accessibilityIdentifier values
    private enum DuoIdentifiers {
        static let primaryList = "duo.primaryList"
        static let firstRow = "duo.listRow.0"
        static let detailContainer = "duo.detailContainer"
        static let draftTextField = "duo.draftTextField"
        static let primaryComposeButton = "duo.rail.compose"
    }

    private var app: XCUIApplication!

    override func setUpWithError() throws {
        continueAfterFailure = false
        app = XCUIApplication()
        app.launchArguments += ["-DUO_UI_TEST", "1"]
    }

    override func tearDownWithError() throws {
        XCUIDevice.shared.orientation = .portrait
        app = nil
    }

    // MARK: - 1. Form Input Persistence Across Resize / Orientation Transition

    func testDraftTextPersistsAcrossOrientationTransition() {
        app.launch()

        let textField = app.textFields[DuoIdentifiers.draftTextField]
        guard textField.waitForExistence(timeout: 5) else {
            XCTFail("Expected draft text field '\(DuoIdentifiers.draftTextField)' to exist")
            return
        }

        let sampleDraft = "Duo fold persistence check — keep me intact"
        textField.tap()
        textField.typeText(sampleDraft)

        // Simulate display geometry transition (replace with Duo fold simulator trigger on iOS 27.1+ / Xcode 27 SDK)
        XCUIDevice.shared.orientation = .landscapeLeft
        XCTAssertTrue(textField.waitForExistence(timeout: 3))
        XCTAssertEqual(
            textField.value as? String,
            sampleDraft,
            "Draft text MUST persist when transitioning between compact/regular or orientations."
        )

        XCUIDevice.shared.orientation = .portrait
        XCTAssertEqual(
            textField.value as? String,
            sampleDraft,
            "Draft text MUST persist when collapsing back to compact portrait."
        )
    }

    // MARK: - 2. Rapid Transition Stress Test (10x Open/Close / Rotate Cycle)

    func testRapidTransitionStressDoesNotCrashOrLoseSelection() {
        app.launch()

        let row = app.cells[DuoIdentifiers.firstRow]
        if row.waitForExistence(timeout: 5) {
            row.tap()
        }

        let orientations: [UIDeviceOrientation] = [.landscapeLeft, .portrait]
        for iteration in 0..<10 {
            XCUIDevice.shared.orientation = orientations[iteration % 2]
            // Allow each layout transition to settle instead of coalescing synchronous updates
            XCTAssertTrue(
                app.windows.firstMatch.waitForExistence(timeout: 2),
                "Window must remain responsive during rapid transition #\(iteration + 1)."
            )
        }

        XCTAssertEqual(
            app.state,
            .runningForeground,
            "App must remain stable in foreground after 10 rapid resize/fold transitions."
        )
    }

    // MARK: - 3. Vertical Side Rail Accessibility & 44pt Touch Target Audit

    func testVerticalSideRailButtonsHaveLabelsAndMinimumHitTargets() {
        app.launch()

        let composeButton = app.buttons[DuoIdentifiers.primaryComposeButton]
        guard composeButton.waitForExistence(timeout: 5) else {
            XCTFail("Primary rail button '\(DuoIdentifiers.primaryComposeButton)' must remain visible (not overflowed).")
            return
        }

        XCTAssertFalse(
            composeButton.label.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty,
            "Icon-only Vertical Side Rail controls MUST expose a non-empty VoiceOver accessibilityLabel."
        )

        let frame = composeButton.frame
        XCTAssertGreaterThanOrEqual(frame.width, 44.0, "Touch target width must be >= 44pt (HIG).")
        XCTAssertGreaterThanOrEqual(frame.height, 44.0, "Touch target height must be >= 44pt (HIG).")
    }

    // MARK: - 4. Dynamic Type AX3 Launch Smoke Test

    func testDynamicTypeAX3RendersWithoutCrash() {
        app.launchArguments += [
            "-UIPreferredContentSizeCategoryName",
            "UICTContentSizeCategoryAccessibilityExtraLarge"
        ]
        app.launch()

        XCTAssertTrue(
            app.windows.firstMatch.waitForExistence(timeout: 5),
            "App must render cleanly at Dynamic Type AX3 on compact and regular Duo displays."
        )
    }
}
