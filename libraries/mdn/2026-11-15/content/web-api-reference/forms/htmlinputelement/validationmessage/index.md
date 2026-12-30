---
title: "HTMLInputElement: validationMessage property"
short-title: validationMessage
slug: Web/API/HTMLInputElement/validationMessage
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.validationMessage
---

The **`validationMessage`** read-only property of the `HTMLInputElement` interface returns a string representing a localized message that describes the validation constraints that the `<input>` control does not satisfy (if any).

If the `<input>` element is not a candidate for constraint validation (`HTMLInputElement.willValidate` is `false`), or it satisfies its constraints, the value is the empty string (`""`).

If the element is a candidate for constraint validation (`willValidate` is `true`) and the constraints are not met (the `HTMLInputElement.validity` object's `valid` property is `false`), the value is the error message that would be shown to the user during validation.

## Value

A string.

## Example

```js
const input = document.getElementById("myInput");
const errorMessage = input.validationMessage;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.validationMessage`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/validationMessage#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.validationMessage`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/validationMessage#browser_compatibility>_

## See also

- `<input>`
- `HTMLInputElement`
- `HTMLInputElement.willValidate`
- `HTMLInputElement.validity`
- `HTMLInputElement.checkValidity()`
- `HTMLInputElement.reportValidity()`
- `HTMLInputElement.setCustomValidity()`
- [Learn: Client-side form validation](/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
- [Guide: Constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation)
- CSS `:valid` and `:invalid` pseudo-classes
