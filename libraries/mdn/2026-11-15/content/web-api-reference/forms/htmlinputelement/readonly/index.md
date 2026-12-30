---
title: "HTMLInputElement: readOnly property"
short-title: readOnly
slug: Web/API/HTMLInputElement/readOnly
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.readOnly
---

The **`readOnly`** property of the `HTMLInputElement` interface indicates that the user cannot modify the value of the `<input>`. It reflects the `<input>` element's [`readonly`](/en-US/docs/Web/HTML/Reference/Elements/input#readonly) boolean attribute; returning `true` if the attribute is present and `false` when omitted.

Unlike a form control with a true `disabled` property, a true `readOnly` property value does not prevent the user from clicking or selecting in the control.

While the HTML `readonly` attribute is ignored if the type is `hidden`, `range`, `color`, `checkbox`, `radio`, `file`, `submit`, `reset`, `button`, and `image`, the `readOnly` property is `true` for these input types if the attribute is present, `false` otherwise.

## Value

A boolean.

## Examples

```js
const inputElement = document.getElementById("total");
console.log(inputElement.readOnly);
inputElement.readOnly = true;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.readOnly`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/readOnly#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.readOnly`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/readOnly#browser_compatibility>_

## See also

- `<input>`
- `HTMLInputElement.disabled`
- `:read-only` pseudo-class
