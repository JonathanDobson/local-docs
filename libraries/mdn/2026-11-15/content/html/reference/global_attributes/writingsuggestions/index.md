---
title: "`writingsuggestions` HTML global attribute"
short-title: writingsuggestions
slug: Web/HTML/Reference/Global_attributes/writingsuggestions
page-type: html-attribute
browser-compat: html.global_attributes.writingsuggestions
sidebar: htmlsidebar
---

The **`writingsuggestions`** [global attribute](/en-US/docs/Web/HTML/Reference/Global_attributes) is an enumerated attribute indicating if browser-provided writing suggestions should be enabled under the scope of the element or not.

Some browsers provide writing suggestions to users as they type in editable fields. Suggestions usually appear as grayed-out text positioned after the text cursor, completing the user's sentence. While this can be helpful to users, developers might want to turn writing suggestions off in some cases, such as when providing site-specific writing suggestions.

The `writingsuggestions` attribute can be set on editable fields such as `<input>` or `<textarea>` elements, or on other HTML elements to control the behavior of the browser's suggestions on sections of a page, or on the entire page.

## Syntax

In browsers that support them, writing suggestions are enabled by default. To disable them, set the `writingsuggestions` attribute's value to `false`. Setting the attribute's value to `true`, or omitting the value, enables writing suggestions.

To disable writing suggestions:

```html
<input type="text" writingsuggestions="false" />
```

To enable writing suggestions:

```html
<input type="text" />
<input type="text" writingsuggestions />
<input type="text" writingsuggestions="true" />
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `html.global_attributes.writingsuggestions`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/writingsuggestions#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `html.global_attributes.writingsuggestions`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/writingsuggestions#browser_compatibility>_

## See also

- [`autocomplete`](/en-US/docs/Web/HTML/Reference/Attributes/autocomplete) attribute
- [`spellcheck`](/en-US/docs/Web/HTML/Reference/Global_attributes/spellcheck) attribute
- [`contenteditable`](/en-US/docs/Web/HTML/Reference/Global_attributes/contenteditable) attribute
- `<textarea>`
- `<input>`
- `<datalist>` and [`list`](/en-US/docs/Web/HTML/Reference/Elements/input#list) attribute
