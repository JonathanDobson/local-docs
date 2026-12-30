---
title: "HTMLFormElement: autocomplete property"
short-title: autocomplete
slug: Web/API/HTMLFormElement/autocomplete
page-type: web-api-instance-property
browser-compat: api.HTMLFormElement.autocomplete
---

The **`autocomplete`** property of the `HTMLFormElement` interface indicates whether the value of the form's controls can be automatically completed by the browser. It reflects the `<form>` element's [`autocomplete`](/en-US/docs/Web/HTML/Reference/Attributes/autocomplete) attribute.

## Value

A string; the value `"off"` if explicitly set to `"off"`, and otherwise always `"on"`.

## Examples

```js
const formElement = document.getElementById("name");
console.log(formElement.autocomplete);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.autocomplete`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/autocomplete#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.autocomplete`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/autocomplete#browser_compatibility>_

## See also

- `<form>`
- HTML [`autocomplete`](/en-US/docs/Web/HTML/Reference/Attributes/autocomplete) attribute
- ARIA [`aria-autocomplete`](/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-autocomplete) attribute
- [Turning off autocompletion](/en-US/docs/Web/Security/Practical_implementation_guides/Turning_off_form_autocompletion)
