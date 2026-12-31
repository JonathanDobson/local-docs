---
title: "HTMLFormElement: relList property"
short-title: relList
slug: Web/API/HTMLFormElement/relList
page-type: web-api-instance-property
browser-compat: api.HTMLFormElement.relList
---

The read-only **`relList`** property of the `HTMLFormElement` returns a live `DOMTokenList` object containing the set of link types indicating the relationship between the resource represented by the `<form>` element and the current document. It reflects the `<form>` element's [`rel`](/en-US/docs/Web/HTML/Reference/Attributes/rel) content attribute.

## Value

A live `DOMTokenList` object.

Although the `relList` property itself is read-only in the sense that you can't replace the `DOMTokenList` object, you can still assign to the `relList` property directly, which is equivalent to assigning to its `value` property. You can also modify the `DOMTokenList` object using the `add()`, `remove()`, `replace()`, and `toggle()` methods.

## Examples

```js
const form = document.querySelector("form");
form.relList.forEach((relEntry) => {
  console.log(relEntry);
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLFormElement.relList`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/relList#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLFormElement.relList`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/relList#browser_compatibility>_

## See also

- `HTMLAnchorElement.relList`
- `HTMLLinkElement.relList`
- `HTMLFormElement.rel`
