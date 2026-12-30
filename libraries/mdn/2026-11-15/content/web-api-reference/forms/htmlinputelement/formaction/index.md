---
title: "HTMLInputElement: formAction property"
short-title: formAction
slug: Web/API/HTMLInputElement/formAction
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.formAction
---

The **`formAction`** property of the `HTMLInputElement` interface is the URL of the program that is executed on the server when the form that owns this control is submitted. It reflects the value of the `<input>`'s [`formaction`](/en-US/docs/Web/HTML/Reference/Elements/input#formaction) attribute.

This property is valid only for [`submit`](/en-US/docs/Web/HTML/Reference/Elements/input/submit) and [`image`](/en-US/docs/Web/HTML/Reference/Elements/input/image) `<input>` elements.

Its value overrides the `action` property of the `HTMLFormElement` interface if the form is submitted via the input. This property can be retrieved or set.

## Value

A string. The URL for form submission.

## Examples

```js
inputElement.formAction = "/cgi-bin/publish";
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.formAction`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formAction#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.formAction`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formAction#browser_compatibility>_

## See also

- `HTMLInputElement.formEnctype`
- `HTMLInputElement.formMethod`
- `HTMLInputElement.formNoValidate`
- `HTMLInputElement.formTarget`
- [`<input type="submit">`](/en-US/docs/Web/HTML/Reference/Elements/input/submit)
- [`<input type="image">`](/en-US/docs/Web/HTML/Reference/Elements/input/image)
- [Sending form data](/en-US/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data)
