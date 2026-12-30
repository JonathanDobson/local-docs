---
title: "HTMLInputElement: size property"
short-title: size
slug: Web/API/HTMLInputElement/size
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.size
---

The **`size`** property of the `HTMLInputElement` interface defines the number of visible characters displayed. It reflects the `<input>` element's [`size`](/en-US/docs/Web/HTML/Reference/Elements/input#size) attribute.

The `size` property is relevant to the [`text`](/en-US/docs/Web/HTML/Reference/Elements/input/text), [`search`](/en-US/docs/Web/HTML/Reference/Elements/input/search), [`tel`](/en-US/docs/Web/HTML/Reference/Elements/input/tel), [`email`](/en-US/docs/Web/HTML/Reference/Elements/input/email), [`url`](/en-US/docs/Web/HTML/Reference/Elements/input/url), and [`password`](/en-US/docs/Web/HTML/Reference/Elements/input/password) input type only. The value is a non-negative integer greater than zero. If omitted or invalid, the value is `20`.

## Value

An integer.

## Examples

```js
const inputElement = document.getElementById("password");
console.log(inputElement.size);
inputElement.size = 12;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.size`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/size#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.size`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/size#browser_compatibility>_

## See also

- `HTMLInputElement.minLength`
- `HTMLInputElement.maxLength`
- `HTMLSelectElement.size`
