---
source: https://designsystem.digital.gov/components/card/accessibility-tests/
title: "Card accessibility tests"
---

# Card accessibility tests

Any USWDS card component should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Card accessibility status

The USWDS team did 14 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 14 | 9 | 0 | 5 | 0 |

Overview of recent accessibility test results:

- **Passed:** 9
- **Passed with exceptions:** 0
- **Conditional:** 5
- **Failed:** 0

## Test the card in your project

USWDS tests components in isolation.
You need to test the card component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Card accessibility checklist

- [General tests](#general-tests)
- [Zoom magnification tests](#zoom-magnification-tests)
- [Keyboard navigation tests](#keyboard-navigation-tests)
- [Screen reader tests](#screen-reader-tests)

### General tests

Select passing tests

**Color is not the only method used to convey meaning.**
When you view the elements in a card,
you can see and read text, and do not have to rely on color alone for meaning.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- [1.4.1 Use of color](https://www.w3.org/TR/WCAG21/#use-of-color)
- USWDS test status: **Conditional**
- Last test: v3.8.2

- USWDS test status:

  **Conditional**
- Last test: v3.8.2

**Card content meets color contrast requirements.**
When you look at a card and use a color contrast analyzer,
contrast between the text and background color is at least 4:5:1.

- WCAG AA
- [1.4.3 Contrast (Minimum)](https://www.w3.org/TR/WCAG21/#contrast-minimum)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

**Links provide direct location description.**
You can read the text of any link in a card to understand where the link will take you.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- [2.4.4 Link purpose (in context)](https://www.w3.org/TR/WCAG21/#link-purpose-in-context)
- USWDS test status: **Conditional**
- Last test: v3.8.2

- USWDS test status:

  **Conditional**
- Last test: v3.8.2

**Headings are clear and descriptive.**
When you view a card, the heading is clear and concise.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG AA
- [2.4.6 Headings and labels](https://www.w3.org/TR/WCAG21/#headings-and-labels)
- USWDS test status: **Conditional**
- Last test: v3.8.2

- USWDS test status:

  **Conditional**
- Last test: v3.8.2

**Touch target size for all clickable elements meets height and width requirements.**
When you use the browser inspect tool,
the size and spacing of the touch target are at least 24px wide and 24px tall.

- WCAG AA
- [2.5.8 Target Size (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#target-size-minimum)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

### Zoom magnification tests

USWDS performed these tests to check card accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the card component is used.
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

**Using zoom does not obstruct the card elements.**
When you zoom in at 400%, you can see the card content and scroll up and down.
It does not overlap with other page content and there is no loss of information.

- WCAG AA
- [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

### Keyboard navigation tests

USWDS performed these tests to check card accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the card component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the card.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, [use this resource from WebAIM](https://webaim.org/techniques/keyboard/#testing).

Select passing tests

**Content is accessible through keyboard alone.**
When you use only a keyboard, all links and buttons in the card are accessible.

- WCAG A
- [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

**Keyboard actions will not trap focus.**
When you use a keyboard, you can tab into and out of each card,
and you can easily move in and out of content.

- WCAG A
- [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

**Focus follows a logical content order.**
When you navigate through the card with a keyboard,
the focus follows a logical order in relation to other card content.

- WCAG A
- [2.4.3 Focus order](https://www.w3.org/TR/WCAG21/#focus-order)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

**Focus indicator is clearly visible around card interactive elements.**
When you use a keyboard to tab into the card’s interactive elements,
there is a visible outline or other clear indication of focus.

- WCAG AA
- [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

### Screen reader tests

USWDS performed these tests to check card accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the card component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. [VoiceOver for Mac: Getting started guide](https://support.apple.com/guide/voiceover/get-started-vo4be8816d70/mac)
2. [Narrator for Windows: Complete guide to Narrator](https://support.microsoft.com/en-us/windows/complete-guide-to-narrator-e4397a0d-ef4f-b386-d8ae-c172f109bdb1)

Select passing tests

**Screen reader announces groups of cards as an unordered list.**
When you use a screen reader to navigate through a card component,
you hear each card in a group announced as a list item.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
- USWDS test status: **Conditional**
- Last test: v3.8.2

- USWDS test status:

  **Conditional**
- Last test: v3.8.2

**Screen reader announces card content.**
When you use a screen reader to navigate through a card component,
you hear the hierarchy of headings and interactive elements as they are presented on the page.

**This can only be tested in your implementation of the component.**
Be sure to test this in your project.

- WCAG A
- [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
- USWDS test status: **Conditional**
- Last test: v3.8.1

- USWDS test status:

  **Conditional**
- Last test: v3.8.1

**Card content is announced in the same order it appears on the page.**
When you navigate through card content with a screen reader,
the announced content matches the visual presentation.

- WCAG A
- [1.3.2 Meaningful sequence](https://www.w3.org/TR/WCAG21/#meaningful-sequence)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

**Screen reader announces roles and states of links.**
When you use a screen reader and tab through the card’s interactive elements,
you hear each element’s role announced.
If there are links, you will hear if the link has been visited or not.

- WCAG A
- [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
- USWDS test status: **Passed**
- Last test: v3.8.2

- USWDS test status:

  **Passed**
- Last test: v3.8.2

## Share your feedback

- [Propose a new test](https://github.com/uswds/uswds/issues/new?assignees=&labels=Type%3A+Feature+Request&projects=&template=feature_request.yaml&title=USWDS+-+Feature%3A+%5BYOUR+TITLE%5D)
- [Report an error](https://github.com/uswds/uswds/issues/new?assignees=&labels=Type%3A+Bug%2CNeeds%3A+Confirmation&projects=&template=bug_report.yaml&title=USWDS+-+Bug%3A+%5BYOUR+TITLE%5D)

## Latest updates

Meaningful code and guidance updates are listed in the following table:

| Date | USWDS version | Affects | Breaking | Description |
| --- | --- | --- | --- | --- |
| 2025-02-14 | N/A | - Guidance | No | **Added accessibility tests page.** More information: [uswds-site#3101](https://github.com/uswds/uswds-site/pull/3101) |
