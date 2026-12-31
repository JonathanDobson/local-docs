---
title: "HTMLFormElement: rel property"
short-title: rel
slug: Web/API/HTMLFormElement/rel
page-type: web-api-instance-property
browser-compat: api.HTMLFormElement.rel
---

The **`rel`** property of the `HTMLFormElement` interface reflects the [`rel`](/en-US/docs/Web/HTML/Reference/Attributes/rel) attribute. It is a string containing what kinds of links the HTML `<form>` element creates, as a space-separated list of enumerated values.

To retrieve the value as an array of tokens, use `HTMLFormElement.relList`.

## Value

A string.

## Examples

```js
const form = document.querySelector("form");
console.log(form.rel);

form.rel = "noopener noreferrer";
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.rel`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/rel#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.rel`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/rel#browser_compatibility>_

## See also

- `HTMLFormElement.relList`
- `HTMLLinkElement.rel`
- `HTMLAnchorElement.rel`
