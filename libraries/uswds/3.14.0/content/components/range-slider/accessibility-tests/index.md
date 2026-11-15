---
source: https://designsystem.digital.gov/components/range-slider/accessibility-tests/
title: "Range slider accessibility tests"
---

# Range slider accessibility tests

Any USWDS range slider should pass these manual accessibility tests.

Passed WCAG 2.1 AA

## Range slider accessibility status

The USWDS team did 12 tests based on WCAG 2.1 AA success criteria.

Overview of recent accessibility test results:

| Total tests | Passed | Passed with exceptions | Conditional | Failed |
| --- | --- | --- | --- | --- |
| 12 | 12 | 0 | 0 | 0 |

Overview of recent accessibility test results:

- **Passed:** 12
- **Passed with exceptions:** 0
- **Conditional:** 0
- **Failed:** 0

## Test the range slider in your project

USWDS tests components in isolation.
You need to test the range slider component in the context of your own site to ensure compliance with Section 508 accessibility standards.

Use the checklist below.

Follow the "how to test" instructions for each type of assistive technology.

Anyone can test for accessibility.

These quick manual tests don't require special equipment.

## Range slider accessibility checklist

- [General tests](#general-tests)
- [Zoom magnification tests](#zoom-magnification-tests)
- [Keyboard navigation tests](#keyboard-navigation-tests)
- [Screen reader tests](#screen-reader-tests)

### General tests

Select passing tests

**Range slider provides multiple ways to indicate value.**
When operating the range slider, there are visible indicators of value in numbers or words that reflect the position of the slider button.

- WCAG A
- [1.3.3 Sensory characteristics](https://www.w3.org/TR/WCAG21/#sensory-characteristics)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

**Range slider display is consistent on mobile devices.**
When you view the range slider component on mobile devices and tablets, it displays in both portrait and landscape orientation with no loss of functionality.

- WCAG AA
- [1.3.4 Orientation](https://www.w3.org/TR/WCAG21/#orientation)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

**Range slider elements have proper contrast.**
When you use a color contrast analyzer, the contrast between the outline of the range slider button and slider bar is at least 3:1 from their respective surrounding backgrounds.

- WCAG AA
- [1.4.11 Non-text contrast](https://www.w3.org/TR/WCAG21/#non-text-contrast)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

**Value can be selected using only a keyboard.**
You can successfully select a value using only a keyboard. No mouse or dragging action is required.

- WCAG AA
- [2.5.7 Dragging movements (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#dragging-movements)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

**Touch target size for all clickable elements meets height and width requirements.**
The size and spacing of the touch target are at least 24 pixels wide and 24 pixels tall.

- WCAG AA
- [2.5.8 Target Size (WCAG 2.2)](https://www.w3.org/TR/WCAG22/#target-size-minimum)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

**Users can see information about how to operate the range slider.**
Clear, readable information about how to operate the range slider appears above the component.

- WCAG A
- [3.3.2 Labels or instructions](https://www.w3.org/TR/WCAG21/#labels-or-instructions)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

### Zoom magnification tests

USWDS performed these tests to check range slider accessibility and usability for zoom magnification.
For help performing your own zoom magnification tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the range slider component is used.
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

**Using zoom does not obstruct the range slider.**
When you zoom to 400%, you can see and use all elements of the range slider. It does not overlap with other content and no scrolling is needed to operate it.

- WCAG AA
- [1.4.10 Reflow](https://www.w3.org/TR/WCAG21/#reflow)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

### Keyboard navigation tests

USWDS performed these tests to check range slider accessibility and usability for keyboard navigation.
For help performing your own keyboard navigation tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the range slider component is used.
2. Using only your keyboard, press `tab` to navigate forward or `shift` + `tab` to navigate backwards until focus is on the range slider.
3. Use the testing checklist to make sure all functionality works with keyboard navigation.

---

For instruction for using keyboard navigation, [use this resource from WebAIM](https://webaim.org/techniques/keyboard/#testing).

Select passing tests

**Keyboard actions can access all range slider functionality.**
You can use only a keyboard to operate the range slider to increase or decrease the value or type a value into the text field (if available).

- WCAG A
- [2.1.1 Keyboard](https://www.w3.org/TR/WCAG21/#keyboard)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

**Range slider does not trap keyboard focus.**
When you navigate through the range slider with a keyboard, you can easily move into and out to get to other content.

- WCAG A
- [2.1.2 No keyboard trap](https://www.w3.org/TR/WCAG21/#no-keyboard-trap)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

**Focus indicator is clearly visible around range slider elements.**
When using the range slider, a visible indicator indicates the button touch target.

- WCAG AA
- [2.4.7 Focus visible](https://www.w3.org/TR/WCAG21/#focus-visible)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

### Screen reader tests

USWDS performed these tests to check range slider accessibility and usability for screen readers.
For help performing your own screen reader tests, check out the resources in the expandable section below.

1. Navigate to a page on your website where the range slider component is used.
2. Open a dedicated screen reading app or your operating system screen reader.
3. Test with both a keyboard and a mouse to complete the tests in the checklist.

---

Instructions for setting up the screen reader on your operating system:

1. [VoiceOver for Mac: Getting started guide](https://support.apple.com/guide/voiceover/get-started-vo4be8816d70/mac)
2. [Narrator for Windows: Complete guide to Narrator](https://support.microsoft.com/en-us/windows/complete-guide-to-narrator-e4397a0d-ef4f-b386-d8ae-c172f109bdb1)

Select passing tests

**Screen readers announce the range slider component and its function in the form or page.**
When using a screen reader, you hear the name of the component and any relationship the slider has to the form in general. For example, “Select a temperature range” or “Select your satisfaction level with this survey.” You also hear if the range slider is a required element and what purpose or function the range slider has within the form.

- WCAG A
- [1.3.1 Info and relationships](https://www.w3.org/TR/WCAG21/#info-and-relationships)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

**Screen readers announce the value and limit of the range slider.**
When you interact with a range slider with a screen reader, you hear the slider label, the total amount available in the range, and the current value (for example, “50 out of 100”).

- WCAG A
- [4.1.2 Name, role, value](https://www.w3.org/TR/WCAG21/#name-role-value)
- USWDS test status: **Passed**
- Last test: v3.13.0

- USWDS test status:

  **Passed**
- Last test: v3.13.0

## Share your feedback

- [Propose a new test](https://github.com/uswds/uswds/issues/new?assignees=&labels=Type%3A+Feature+Request&projects=&template=feature_request.yaml&title=USWDS+-+Feature%3A+%5BYOUR+TITLE%5D)
- [Report an error](https://github.com/uswds/uswds/issues/new?assignees=&labels=Type%3A+Bug%2CNeeds%3A+Confirmation&projects=&template=bug_report.yaml&title=USWDS+-+Bug%3A+%5BYOUR+TITLE%5D)
