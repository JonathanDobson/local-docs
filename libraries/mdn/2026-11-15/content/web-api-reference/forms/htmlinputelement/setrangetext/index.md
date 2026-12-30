---
title: "HTMLInputElement: setRangeText() method"
short-title: setRangeText()
slug: Web/API/HTMLInputElement/setRangeText
page-type: web-api-instance-method
browser-compat: api.HTMLInputElement.setRangeText
---

The **`HTMLInputElement.setRangeText()`** method replaces a
range of text in an `<input>` or `<textarea>` element with
a new string.

## Syntax

```js-nolint
setRangeText(replacement)
setRangeText(replacement, start)
setRangeText(replacement, start, end)
setRangeText(replacement, start, end, selectMode)
```

### Parameters

- `replacement`
  - : The string to insert.
- `start` _(optional)_
  - : The 0-based index of the first character to replace. Defaults to the current
    `selectionStart` value (the start of the user's current selection).
- `end` _(optional)_
  - : The 0-based index of the character _after_ the last character to replace.
    Defaults to the current `selectionEnd` value (the end of the user's current
    selection).
- `selectMode` _(optional)_
  - : A string defining how the selection should be set after the text has been replaced.
    Possible values:
    - `"select"` selects the newly inserted text.
    - `"start"` moves the selection to just before the inserted text.
    - `"end"` moves the selection to just after the inserted text.
    - `"preserve"` attempts to preserve the selection. This is the default.

### Return value

None (`undefined`).

## Examples

Click the button in this example to replace part of the text in the text box. The newly
inserted text will be highlighted (selected) afterwards.

### HTML

```html
<input
  type="text"
  id="text-box"
  size="30"
  value="This text has NOT been updated." />
<button>Update text</button>
```

### JavaScript

```js
function selectText() {
  const input = document.getElementById("text-box");
  input.focus();
  input.setRangeText("ALREADY", 14, 17, "select");
}

document.querySelector("button").addEventListener("click", selectText);
```

### Result

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.setRangeText`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setRangeText#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.setRangeText`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setRangeText#browser_compatibility>_

## See also

- `<input>`
- `<textarea>`
- `HTMLInputElement`
- `Selection`
