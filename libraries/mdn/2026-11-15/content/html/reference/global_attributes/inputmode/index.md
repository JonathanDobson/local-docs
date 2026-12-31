---
title: "`inputmode` HTML global attribute"
short-title: inputmode
slug: Web/HTML/Reference/Global_attributes/inputmode
page-type: html-attribute
browser-compat: html.global_attributes.inputmode
sidebar: htmlsidebar
---

The **`inputmode`** [global attribute](/en-US/docs/Web/HTML/Reference/Global_attributes) is an [enumerated](/en-US/docs/Glossary/Enumerated) attribute that hints at the type of data that might be entered by the user while editing the element or its contents.
This allows a browser to display an appropriate virtual keyboard.

It is used primarily on `<input>` elements, but is usable on any element in [`contenteditable`](/en-US/docs/Web/HTML/Reference/Global_attributes/contenteditable) mode.

It's important to understand that the `inputmode` attribute doesn't cause any validity requirements to be enforced on input. To require that input conforms to a particular data type, choose an appropriate [`<input>`](/en-US/docs/Web/HTML/Reference/Elements/input#input_types) element type. For specific guidance on choosing `<input>` types, see the [Value](#value) section.

## Value

The attribute can have any of the following values:

- `none`
  - : No virtual keyboard.
    For when the page implements its own keyboard input control.
- `text` (default value)
  - : Standard input keyboard for the user's current locale.
- `decimal`
  - : Fractional numeric input keyboard containing the digits and decimal separator for the user's locale (typically <kbd>.</kbd> or <kbd>,</kbd>).
    Devices may or may not show a minus key (<kbd>-</kbd>).
- `numeric`
  - : Numeric input keyboard, but only requires the digits 0–9.
    Devices may or may not show a minus key.
- `tel`
  - : A telephone keypad input, including the digits 0–9, the asterisk (<kbd>\*</kbd>), and the pound (<kbd>#</kbd>) key.
    Inputs that _require_ a telephone number should typically use `<input type="tel">` instead.
- `search`
  - : A virtual keyboard optimized for search input.
    For instance, the [return/submit key](https://html.spec.whatwg.org/multipage/interaction.html#input-modalities:-the-enterkeyhint-attribute) may be labeled "Search", along with possible other optimizations.
    Inputs that _require_ a search query should typically use `<input type="search">` instead.
- `email`
  - : A virtual keyboard optimized for entering email addresses.
    Typically includes the <kbd>@</kbd>character as well as other optimizations.
    Inputs that _require_ email addresses should typically use `<input type="email">` instead.
- `url`
  - : A keypad optimized for entering URLs.
    This may have the <kbd>/</kbd> key more prominent, for example.
    Enhanced features could include history access and so on.
    Inputs that _require_ a URL should typically use `<input type="url">` instead.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `html.global_attributes.inputmode`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `html.global_attributes.inputmode`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inputmode#browser_compatibility>_

## See also

- All [global attributes](/en-US/docs/Web/HTML/Reference/Global_attributes).
- [`enterkeyhint`](/en-US/docs/Web/HTML/Reference/Global_attributes/enterkeyhint) global attribute
