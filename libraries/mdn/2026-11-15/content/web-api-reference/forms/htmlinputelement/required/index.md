---
title: "HTMLInputElement: required property"
short-title: required
slug: Web/API/HTMLInputElement/required
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.required
---

The **`required`** property of the `HTMLInputElement` interface specifies that the user must fill in a value before submitting a form. It reflects the `<input>` element's [`required`](/en-US/docs/Web/HTML/Reference/Elements/input#required) attribute.

While the HTML boolean `required` attribute is ignored if the type is `hidden`, `range`, `color`, `submit`, `reset`, `button`, and `image`, the `required` property is `true` for these input types if the attribute is present, `false` otherwise.

If a required input doesn't have a value, the `ValidityState` object's read-only `valueMissing` property will be true.

## Value

A boolean.

## Examples

```js
const inputElement = document.getElementById("name");
console.log(inputElement.required);
inputElement.required = true;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.required`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/required#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.required`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/required#browser_compatibility>_

## See also

- `<input>`
- `HTMLInputElement.validity`
- `:required` pseudo-class
