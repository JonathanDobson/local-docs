---
source: https://designsystem.digital.gov/components/step-indicator/accessibility-tests/
title: "Step indicator accessibility tests"
---

# Step indicator accessibility tests

Any USWDS step indicator component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Step indicator accessibility status

The USWDS team did 9 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 9 | 7 | 0 | 2 | 0 |

Overview of recent accessibility test results:

- **Passed:** 7
- **Passed with exceptions:** 0
- **Conditional:** 2
- **Failed:** 0

## Test the step indicator in your project

USWDS tests components in isolation.
You need to test the step indicator component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Step indicator accessibility checklist

- [General tests](#general-tests)
- [Zoom magnification tests](#zoom-magnification-tests)
- [Screen reader tests](#screen-reader-tests)

### General tests

Select passing tests

**Color is not the only method used to convey information.**
When you view the steps of the step indicator, heading text helps you understand what step you are on.

- WCAG A
- [1.4.1 Use of color](https://www.w3.org/TR/WCAG21/#use-of-color)
- USWDS test status: **Passed**
- Last test: v3.8.1

- USWDS test status:

  **Passed**
- Last test: v3.8.1

**Step indicator text and background meet color contrast requirements.**
When you use a color contrast checker, contrast between the text and background is at least 4.5:1.

- WCAG AA
- [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)
- USWDS test status: **Passed**
- Last test: v3.8.1

- USWDS test status:

  **Passed**
- Last test: v3.8.1

**Step indicator bars meet color contrast requirements.**
When you use a color contrast checker to view the step indicator bars, contrast between the bars and background colors is at least 3:1.

- WCAG AA
- [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)
- USWDS test status: **Passed**
- Last test: v3.8.1

- USWDS test status:

  **Passed**
- Last test: v3.8.1

**All headings are clear and descriptive.**
When you view the step indicator, headings that state the current step are clear and concise.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)
- USWDS test status: **Conditional**
- Last test: v3.8.1

- USWDS test status:

  **Conditional**
- Last test: v3.8.1

**Step indicator appears in the same location across pages.**
When you navigate to different pages of a form, the step indicator is in the same place on each page.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- [3.2.3 Consistent navigation](https://www.w3.org/TR/WCAG21/#consistent-navigation)
- USWDS test status: **Conditional**
- Last test: v3.8.1

- USWDS test status:

  **Conditional**
- Last test: v3.8.1

### Zoom magnification tests

USWDS performed these tests to check step indicator accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the step indicator component is used.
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

**Step indicator steps are visible at 400%.**
When you zoom in at 400%, step indicator steps are still visible. Content does not overlap.

- WCAG AA
- [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)
- USWDS test status: **Passed**
- Last test: v3.8.1

- USWDS test status:

  **Passed**
- Last test: v3.8.1

### Screen reader tests

USWDS performed these tests to check step indicator accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the step indicator component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. [VoiceOver for Mac: Getting started guide](https://support.apple.com/guide/voiceover/get-started-vo4be8816d70/mac)
2. [Narrator for Windows: Complete guide to Narrator](https://support.microsoft.com/en-us/windows/complete-guide-to-narrator-e4397a0d-ef4f-b386-d8ae-c172f109bdb1)

Select passing tests

**Screen reader announces steps in indicator.**
When you use a screen reader, you hear the current value of the step indicator.

- WCAG A
- [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
- USWDS test status: **Passed**
- Last test: v3.8.1

- USWDS test status:

  **Passed**
- Last test: v3.8.1

**Screen reader announces steps in the same order they appear on the page.**
When you navigate through the step indicator with a screen reader and arrow keys, each announced step matches the visual label.

- WCAG A
- [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)
- USWDS test status: **Passed**
- Last test: v3.8.1

- USWDS test status:

  **Passed**
- Last test: v3.8.1

**Screen reader announces step indicator list and status.**
When you navigate through the step indicator list with a screen reader and arrow keys, you hear how many list items are within the indicator. If you navigate to an incomplete step, you will hear an incomplete status.

- WCAG A
- [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
- USWDS test status: **Passed**
- Last test: v3.8.1

- USWDS test status:

  **Passed**
- Last test: v3.8.1

## Share your feedback

- [Propose a new test](https://github.com/uswds/uswds/issues/new?assignees=&labels=Type%3A+Feature+Request&projects=&template=feature_request.yaml&title=USWDS+-+Feature%3A+%5BYOUR+TITLE%5D)
- [Report an error](https://github.com/uswds/uswds/issues/new?assignees=&labels=Type%3A+Bug%2CNeeds%3A+Confirmation&projects=&template=bug_report.yaml&title=USWDS+-+Bug%3A+%5BYOUR+TITLE%5D)

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-02-14 | N/A | - Guidance | No | **Added accessibility tests page.** More information: [uswds-site#3098](https://github.com/uswds/uswds-site/pull/3098) |
