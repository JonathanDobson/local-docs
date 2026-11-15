---
source: https://designsystem.digital.gov/components/accordion/accessibility-tests/
title: "Accordion accessibility tests"
---

# Accordion accessibility tests

Any USWDS accordion should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Accordion accessibility status

The USWDS team did 23 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 23 | 21 | 0 | 2 | 0 |

Overview of recent accessibility test results:

- **Passed:** 21
- **Passed with exceptions:** 0
- **Conditional:** 2
- **Failed:** 0

## Test the accordion in your project

USWDS tests components in isolation.
You need to test the accordion component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Accordion accessibility checklist

- [Zoom magnification tests](#zoom-magnification-tests)
- [Keyboard navigation tests](#keyboard-navigation-tests)
- [Screen reader tests](#screen-reader-tests)

### Zoom magnification tests

USWDS performed these tests to check accordion accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the accordion component is used.
2. Enlarge the view of your screen to 200%.
3. Once zoomed, use a mouse to complete the tests in the checklist.

---

Use one of the following methods to control screen magnification in your browser:

1. **Windows OS**: Click `ctrl` while using the scroll wheel on your mouse until you see "200%" appear in the top right of your screen.
   Or, click `ctrl` + `+` until you see "200%" appear in the top right of your screen.
   (To reset the zoom to the original value, click `ctrl` + `0`.)
2. **Mac OS**: Click `command` + `+` until you see "200%" appear in the top right of your screen.
   (To reset the zoom to the original value, click `command` + `0`.)
3. **Browser settings**: Customize your browser settings to display pages at 200%.

Select passing tests

**No need to scroll horizontally when screen is magnified.**
When you zoom to 200%,
accordion panels do not require horizontal scrolling.

- WCAG AA
- [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Focus indicator is clear when screen is magnified.**
When you zoom to 200% and navigate through items with the tab key,
each item has a focus highlight that is clear and visible.

- WCAG AA
- [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Content does not get cut off when screen is magnified.**
When you zoom to 200%,
no content is cut off.

- WCAG AA
- [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Content does not overlap when screen is magnified.**
When you zoom to 200%,
no text or images in the content overlap.

- WCAG AA
- [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Content is not obscured by page elements when screen is magnified.**
When you zoom to 200%,
the accordion panels are not obscured by any other page elements (like pop-ups or images).

- WCAG AA
- [1.4.4 Resize text](https://www.w3.org/TR/WCAG21/#resize-text)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

### Keyboard navigation tests

USWDS performed these tests to check accordion accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the accordion component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the accordion.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, [use this resource from WebAIM](https://webaim.org/techniques/keyboard/#testing).

Select passing tests

**Interactive elements work after tabbing.**
When you use the `tab` key to navigate into an open accordion panel,
each interactive item inside that panel (like a link) is selectable.

- WCAG A
- [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Accordion panel opens with keyboard interaction.**
When you use the `enter` key or the `spacebar` on a closed panel,
the panel opens (expands).

- WCAG A
- [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Accordion panel closes with keyboard interaction.**
When you use the `enter` key or the `spacebar` on an open panel,
the panel closes (collapses).

- WCAG A
- [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Accordion panel does not toggle on hover.**
When you hover or focus on any accordion panel,
the panel neither opens nor closes.

- WCAG A
- [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Focus moves out of the accordion without closing the panel.**
When you navigate out of the accordion,
it does not close.

- WCAG A
- [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Focus moves forward with keyboard interaction.**
When you navigate through items with the `tab` key,
the order in which the visible focus proceeds from item to item is logical.
(For example, the focus doesn’t skip a link or accordion heading.)

- WCAG A
- [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Focus moves backwards with keyboard interaction.**
When you navigate through items with `shift` + `tab`,
the visible focus moves to the previous focusable elements without skipping any items.

- WCAG A
- [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Focus stays on the panel header.**
When you use the enter key or the `spacebar` on a closed panel,
the focus highlight stays on the panel header.

- WCAG A
- [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Focus indicator is clear on the accordion panel.**
When you tab onto an accordion panel,
the focus highlight is clear and visible.

- WCAG AA
- [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Focus indicator is clear on interactive items.**
When you navigate through interactive content items (like links) with the tab key,
each item has a focus highlight that is clear and visible.

- WCAG AA
- [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

### Screen reader tests

USWDS performed these tests to check accordion accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the accordion component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. [VoiceOver for Mac: Getting started guide](https://support.apple.com/guide/voiceover/get-started-vo4be8816d70/mac)
2. [Narrator for Windows: Complete guide to Narrator](https://support.microsoft.com/en-us/windows/complete-guide-to-narrator-e4397a0d-ef4f-b386-d8ae-c172f109bdb1)

Select passing tests

**Focus moves in a logical order when using a screen reader.**
When you use a screen reader and navigate between accordion panels,
the order in which the focus proceeds from item to item is logical.
(For example, the focus doesn’t skip a link or accordion heading.)

- WCAG A
- [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Focus indicator is visible when using a screen reader.**
When you use a screen reader and navigate between accordion panels,
the virtual cursor (or JAWS focus) moves from one header to the next.

- WCAG A
- [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Heading levels are logical.**
When you use a screen reader and navigate through the accordion panel headings,
the heading levels are the correct level for the page outline.

**This can only be tested in the context of your page.**
Be sure to test this in your project.

- WCAG AA
- [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)
- USWDS test status: **Conditional**
- Last test: v3.5.0

- USWDS test status:

  **Conditional**
- Last test: v3.5.0

**Heading levels are consistent.**
When you use a screen reader and navigate through the accordion panel headings,
each accordion panel’s heading level is the same.
(Typically this is a heading level 2 or 3.)

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)
- USWDS test status: **Conditional**
- Last test: v3.5.0

- USWDS test status:

  **Conditional**
- Last test: v3.5.0

**Screen reader announces “collapsed” state.**
When you use a screen reader and navigate to a closed panel,
the screen reader announces that the content is “collapsed.”

- WCAG A
- [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
- USWDS test status: **Passed**
- Last test: v3.8.0

- USWDS test status:

  **Passed**
- Last test: v3.8.0

**Screen reader announces “expanded” state.**
When you use a screen reader and navigate to an open panel,
the screen reader announces that the content is “expanded.”

- WCAG AA
- [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)
- USWDS test status: **Passed**
- Last test: v3.8.0

- USWDS test status:

  **Passed**
- Last test: v3.8.0

**Screen reader announces “expanded” state with expected keys.**
When you use a screen reader and use the `enter` key or the `spacebar` on a closed panel,
the screen reader announces that the content is “expanded.”

- WCAG AA
- [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

**Screen reader announces “collapsed” state with expected keys.**
When you use a screen reader and use the `enter` key or the `spacebar` on an open panel,
the screen reader announces that the content is “collapsed.”

- WCAG AA
- [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)
- USWDS test status: **Passed**
- Last test: v3.5.0

- USWDS test status:

  **Passed**
- Last test: v3.5.0

## Share your feedback

- [Propose a new test](https://github.com/uswds/uswds/issues/new?assignees=&labels=Type%3A+Feature+Request&projects=&template=feature_request.yaml&title=USWDS+-+Feature%3A+%5BYOUR+TITLE%5D)
- [Report an error](https://github.com/uswds/uswds/issues/new?assignees=&labels=Type%3A+Bug%2CNeeds%3A+Confirmation&projects=&template=bug_report.yaml&title=USWDS+-+Bug%3A+%5BYOUR+TITLE%5D)

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-03-29 | N/A | - Guidance | No | **Updated the test status for announcing the “collapsed” and “expanded” states from “Passed with exceptions” to “Passed”.** We determined that the flagged issue was isolated to our documentation site and fixed the issue. More information: [uswds-site#2557](https://github.com/uswds/uswds-site/pull/2557) |
| 2024-01-17 | N/A | - Guidance | No | **Added accessibility tests page.** More information: [uswds-site#2138](https://github.com/uswds/uswds-site/pull/2138) |
