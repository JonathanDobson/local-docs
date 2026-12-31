---
title: "HTMLInputElement: willValidate property"
short-title: willValidate
slug: Web/API/HTMLInputElement/willValidate
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.willValidate
---

The **`willValidate`** read-only property of the `HTMLInputElement` interface indicates whether the `<input>` element is a candidate for [constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation). It is `false` if any conditions bar it from constraint validation, including:

- Its `type` is one of `hidden`, `reset` or `button`;
- It has a `<datalist>` ancestor;
- Its `disabled` property is `true`.

## Value

A boolean value.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.willValidate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/willValidate#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.willValidate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/willValidate#browser_compatibility>_

## See also

- `HTMLInputElement.checkValidity()`
- `<input>`
- `<form>`
- [Learn: Client-side form validation](/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
- [Guide: Constraint validation](/en-US/docs/Web/HTML/Guides/Constraint_validation)
