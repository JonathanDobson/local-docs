---
title: "HTMLInputElement: alpha property"
short-title: alpha
slug: Web/API/HTMLInputElement/alpha
page-type: web-api-instance-property
status:
  - experimental
browser-compat: api.HTMLInputElement.alpha
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The **`alpha`** property of the `HTMLInputElement` interface reflects the `<input>` element's [`alpha`](/en-US/docs/Web/HTML/Reference/Elements/input/color#alpha) attribute, which indicates whether the CSS color's alpha component can be manipulated by the end user and does not have to be fully opaque. It is only relevant to [color](/en-US/docs/Web/HTML/Reference/Elements/input/color) controls.

## Value

A boolean value.

## Examples

```html
<input id="color-picker" type="color" alpha />
```

```js
const colorInput = document.getElementById("color-picker");

if (colorInput.alpha) {
  // Color values contain an alpha component
} else {
  // We have fully opaque color values
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.alpha`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alpha#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.alpha`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alpha#browser_compatibility>_

## See also

- [`<input type="color">`](/en-US/docs/Web/HTML/Reference/Elements/input/color)
