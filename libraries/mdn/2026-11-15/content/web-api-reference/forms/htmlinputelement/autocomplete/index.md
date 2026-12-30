---
title: "HTMLInputElement: autocomplete property"
short-title: autocomplete
slug: Web/API/HTMLInputElement/autocomplete
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.autocomplete
---

The **`autocomplete`** property of the `HTMLInputElement` interface indicates whether the value of the control can be automatically completed by the browser. It reflects the `<input>` element's [`autocomplete`](/en-US/docs/Web/HTML/Reference/Attributes/autocomplete) attribute.

## Value

A string; the value of the `autocomplete` attribute (`"on"`, `"off"`, a [`<token-list>`](/en-US/docs/Web/HTML/Reference/Attributes/autocomplete#token_list_tokens)), or the empty string `""` if unspecified.

## Examples

```js
const inputElement = document.getElementById("name");
console.log(inputElement.autocomplete);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.autocomplete`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/autocomplete#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.autocomplete`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/autocomplete#browser_compatibility>_

## See also

- `<input>`
- `HTMLInputElement.value`
- HTML [`autocomplete`](/en-US/docs/Web/HTML/Reference/Attributes/autocomplete) attribute
- ARIA [`aria-autocomplete`](/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-autocomplete) attribute
- [Turning off autocompletion](/en-US/docs/Web/Security/Practical_implementation_guides/Turning_off_form_autocompletion)
