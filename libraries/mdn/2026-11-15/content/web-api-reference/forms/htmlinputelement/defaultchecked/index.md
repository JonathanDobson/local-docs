---
title: "HTMLInputElement: defaultChecked property"
short-title: defaultChecked
slug: Web/API/HTMLInputElement/defaultChecked
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.defaultChecked
---

The **`defaultChecked`** property of the `HTMLInputElement` interface specifies the default checkedness state of the element. This property reflects the `<input>` element's [`checked`](/en-US/docs/Web/HTML/Reference/Elements/input#checked) attribute.

The boolean [`checked`](/en-US/docs/Web/HTML/Reference/Elements/input#checked) attribute is valid for the `radio` ([`<input type="radio">`](/en-US/docs/Web/HTML/Reference/Elements/input/radio)) and `checkbox` ([`<input type="checkbox">`](/en-US/docs/Web/HTML/Reference/Elements/input/checkbox)) input types. The presence of the attribute sets the `defaultChecked` property to `true`.

## Value

A boolean.

## Examples

```js
const inputElement = document.getElementById("contactMail");
console.log(inputElement.defaultChecked);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.defaultChecked`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/defaultChecked#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.defaultChecked`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/defaultChecked#browser_compatibility>_

## See also

- `<input>`
- `:default` pseudo-class
- `:checked` pseudo-class
