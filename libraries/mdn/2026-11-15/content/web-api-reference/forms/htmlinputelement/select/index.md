---
title: "HTMLInputElement: select() method"
short-title: select()
slug: Web/API/HTMLInputElement/select
page-type: web-api-instance-method
browser-compat: api.HTMLInputElement.select
---

The **`select()`** method of the `HTMLInputElement` interface selects all the text in an `<input>` element that includes a text field.

Calling `element.select()` will not necessarily focus the input, so it is often used with `HTMLElement.focus()`.

## Syntax

```js-nolint
select()
```

### Parameters

None.

### Return value

None (`undefined`).

## Examples

Click the button in this example to select all the text in the `<input>` element.

### HTML

```html
<input type="text" id="text-box" size="20" value="Hello world!" />
<button>Select text</button>
```

### JavaScript

```js
function selectText() {
  const input = document.getElementById("text-box");
  input.focus();
  input.select();
}

document.querySelector("button").addEventListener("click", selectText);
```

### Result

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.select`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.select`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select#browser_compatibility>_

## See also

- `HTMLInputElement`
- `HTMLInputElement.setSelectionRange()`
