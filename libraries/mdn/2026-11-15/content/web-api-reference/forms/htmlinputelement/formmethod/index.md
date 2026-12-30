---
title: "HTMLInputElement: formMethod property"
short-title: formMethod
slug: Web/API/HTMLInputElement/formMethod
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.formMethod
---

The **`formMethod`** property of the `HTMLInputElement` interface is the HTTP method used to submit the `<form>` if the `<input>` element is the control that submits the form. It reflects the value of the `<input>`'s [`formmethod`](/en-US/docs/Web/HTML/Reference/Elements/input#formmethod) attribute.

This property is valid only for [`submit`](/en-US/docs/Web/HTML/Reference/Elements/input/submit) and [`image`](/en-US/docs/Web/HTML/Reference/Elements/input/image) `<input>` elements.

The value overrides the `method` property of the `HTMLFormElement` interface if the form is submitted via the input. This property can be retrieved or set. If set with an empty or invalid value, the invalid default value is `"get"`. If not set at all, the value is the empty string (`""`).

## Value

A string; `"post"`, `"get"`, `"dialog"`, or `""`.

## Examples

```js
inputElement.formMethod = "post";
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.formMethod`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formMethod#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.formMethod`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formMethod#browser_compatibility>_

## See also

- `HTMLInputElement.formAction`
- `HTMLInputElement.formEnctype`
- `HTMLInputElement.formNoValidate`
- `HTMLInputElement.formTarget`
- `HTMLFormElement.method`
- [`<input type="submit">`](/en-US/docs/Web/HTML/Reference/Elements/input/submit)
- [`<input type="image">`](/en-US/docs/Web/HTML/Reference/Elements/input/image)
- [Sending form data](/en-US/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data)
