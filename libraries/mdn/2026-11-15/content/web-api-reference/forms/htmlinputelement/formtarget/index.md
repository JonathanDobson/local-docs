---
title: "HTMLInputElement: formTarget property"
short-title: formTarget
slug: Web/API/HTMLInputElement/formTarget
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.formTarget
---

The **`formTarget`** property of the `HTMLInputElement` interface is the tab, window, or iframe where the response of the submitted `<form>` is to be displayed. It reflects the value of the `<input>` element's [`formtarget`](/en-US/docs/Web/HTML/Reference/Elements/input#formtarget) attribute.

This property is valid only for [`submit`](/en-US/docs/Web/HTML/Reference/Elements/input/submit) and [`image`](/en-US/docs/Web/HTML/Reference/Elements/input/image) `<input>` elements.

Its value overrides the `target` property of the `HTMLFormElement` interface if the form is submitted via the input. This property can be retrieved or set. If not set, the value is the empty string (`""`).

## Value

A string.

## Examples

```js
inputElement.formTarget = "_blank";
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.formTarget`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formTarget#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.formTarget`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formTarget#browser_compatibility>_

## See also

- `HTMLInputElement.formAction`
- `HTMLInputElement.formEnctype`
- `HTMLInputElement.formNoValidate`
- `HTMLInputElement.formMethod`
- `HTMLFormElement.target`
- [`<input type="submit">`](/en-US/docs/Web/HTML/Reference/Elements/input/submit)
- [`<input type="image">`](/en-US/docs/Web/HTML/Reference/Elements/input/image)
- [Sending form data](/en-US/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data)
