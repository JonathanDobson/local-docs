---
title: "HTMLFormElement: noValidate property"
short-title: noValidate
slug: Web/API/HTMLFormElement/noValidate
page-type: web-api-instance-property
browser-compat: api.HTMLFormElement.noValidate
---

The **`noValidate`** property of the `HTMLFormElement` interface is a boolean value indicating if the `<form>` will bypass [constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation) when submitted. It reflects the `<form>` element's [`novalidate`](/en-US/docs/Web/HTML/Reference/Elements/form#novalidate) attribute; if the attribute present, the value is `true`.

If this attribute is not set or the value is set to `false`, the form is validated. This can be overridden by setting the `HTMLInputElement.formNoValidate` or `HTMLButtonElement.formNoValidate` property to `true`, either via JavaScript or the HTML `formnovalidate` attribute, for the control used to submit the form.

This property can be retrieved or set.

## Value

A boolean.

## Examples

```js
const element = document.getElementById("myForm");
console.log(element.noValidate);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.noValidate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/noValidate#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.noValidate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/noValidate#browser_compatibility>_

## See also

- `HTMLFormElement.reportValidity()`
- `HTMLFormElement.checkValidity()`
- `HTMLFormElement.action`
- `HTMLFormElement.enctype`
- `HTMLFormElement.method`
- `HTMLFormElement.target`
- `<form>`
- [Learn: Client-side form validation](/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
- [Guide: Constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation)
