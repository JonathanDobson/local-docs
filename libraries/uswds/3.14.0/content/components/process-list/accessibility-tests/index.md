---
source: https://designsystem.digital.gov/components/process-list/accessibility-tests/
title: "Process list accessibility tests"
---

# Process list accessibility tests

Any USWDS process list component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Process list accessibility status

The USWDS team did 6 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 6 | 2 | 0 | 4 | 0 |

Overview of recent accessibility test results:

- **Passed:** 2
- **Passed with exceptions:** 0
- **Conditional:** 4
- **Failed:** 0

## Test the process list in your project

USWDS tests components in isolation.
You need to test the process list component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Process list accessibility checklist

- [General tests](#general-tests)
- [Screen reader tests](#screen-reader-tests)

### General tests

Select passing tests

**Headings are structured in a logical order.**
When you interact with a process list, you understand headings move in a logical order. For example, headings move from `h2` to `h3`.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
- USWDS test status: **Conditional**
- Last test: v3.10.0

- USWDS test status:

  **Conditional**
- Last test: v3.10.0

**Circled numbers, text, and background in the process list meet color contrast requirements.**
When you use a color contrast checker to view the process list, contrast between text, the number color and background color is at least 4.5:1.

- WCAG AA
- [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

**All headings are clear and descriptive.**
When you view the process list, the headings are clear and concise.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)
- USWDS test status: **Conditional**
- Last test: v3.8.2

- USWDS test status:

  **Conditional**
- Last test: v3.8.2

**Step content is written in plain language.**
When you read content and steps in the process list, the information is easy to understand. Steps are written at the appropriate level for the audience.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AAA
- [3.1.5 Reading level](https://www.w3.org/TR/WCAG21/#reading-level)
- USWDS test status: **Conditional**
- Last test: v3.8.2

- USWDS test status:

  **Conditional**
- Last test: v3.8.2

### Screen reader tests

USWDS performed these tests to check process list accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the process list component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. [VoiceOver for Mac: Getting started guide](https://support.apple.com/guide/voiceover/get-started-vo4be8816d70/mac)
2. [Narrator for Windows: Complete guide to Narrator](https://support.microsoft.com/en-us/windows/complete-guide-to-narrator-e4397a0d-ef4f-b386-d8ae-c172f109bdb1)

Select passing tests

**Screen reader announces list name and nested lists.**
When you interact with a process list with a screen reader, you hear the list label, the list item names, and how many list items there are.

- WCAG A
- [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

**Screen reader announces location of process list and order of steps to match visual order on screen.**
When you use a screen reader to tab into the process list, the number of list items are announced before the first step in the process is described.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)
- USWDS test status: **Conditional**
- Last test: v3.8.2

- USWDS test status:

  **Conditional**
- Last test: v3.8.2

## Share your feedback

- [Propose a new test](https://github.com/uswds/uswds/issues/new?assignees=&labels=Type%3A+Feature+Request&projects=&template=feature_request.yaml&title=USWDS+-+Feature%3A+%5BYOUR+TITLE%5D)
- [Report an error](https://github.com/uswds/uswds/issues/new?assignees=&labels=Type%3A+Bug%2CNeeds%3A+Confirmation&projects=&template=bug_report.yaml&title=USWDS+-+Bug%3A+%5BYOUR+TITLE%5D)

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2024-12-18 | N/A | - Guidance | No | **Added accessibility tests page.** More information: [uswds-site#3007](https://github.com/uswds/uswds-site/pull/3007) |
