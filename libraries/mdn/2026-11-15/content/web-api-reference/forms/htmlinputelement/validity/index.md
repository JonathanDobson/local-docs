---
title: "HTMLInputElement: validity property"
short-title: validity
slug: Web/API/HTMLInputElement/validity
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.validity
---

The **`validity`** read-only property of the `HTMLInputElement` interface returns a `ValidityState` object that represents the validity states this element is in.

## Value

A `ValidityState` object.

## Examples

The following example gets the validity state of an input element and processes it if it is not valid:

```js
const input = document.getElementById("myInput");
const validityState = input.validity;
if (!validityState.valid) {
  // Test each validity state
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.validity`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/validity#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.validity`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/validity#browser_compatibility>_

## See also

- `HTMLInputElement.checkValidity()`
- `<input>`
- `<form>`
- [Learn: Client-side form validation](/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
- [Guide: Constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation)
