---
title: "HTMLInputElement: formNoValidate property"
short-title: formNoValidate
slug: Web/API/HTMLInputElement/formNoValidate
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.formNoValidate
---

The **`formNoValidate`** property of the `HTMLInputElement` interface is a boolean value indicating if the `<form>` will bypass [constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation) when submitted via the `<input>`. It reflects the `<input>` element's [`formnovalidate`](/en-US/docs/Web/HTML/Reference/Elements/input#formnovalidate) attribute.

This property is valid only for [`submit`](/en-US/docs/Web/HTML/Reference/Elements/input/submit) and [`image`](/en-US/docs/Web/HTML/Reference/Elements/input/image) `<input>` elements.

Its value overrides the `noValidate` property of the `HTMLFormElement` interface if the form is submitted via the input. This property can be retrieved or set.

## Value

A boolean.

## Examples

```js
const inputElement = document.getElementById("myInput");
console.log(inputElement.formNoValidate);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.formNoValidate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formNoValidate#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.formNoValidate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formNoValidate#browser_compatibility>_

## See also

- `HTMLInputElement.reportValidity()`
- `HTMLInputElement.checkValidity()`
- `HTMLInputElement.formAction`
- `HTMLInputElement.formEnctype`
- `HTMLInputElement.formMethod`
- `HTMLInputElement.formTarget`
- [`<input type="submit">`](/en-US/docs/Web/HTML/Reference/Elements/input/submit)
- [`<input type="image">`](/en-US/docs/Web/HTML/Reference/Elements/input/image)
- `<form>`
- `HTMLFormElement.noValidate`
- `HTMLButtonElement.formNoValidate`
- [Learn: Client-side form validation](/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
- [Guide: Constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation)
