---
title: "HTMLInputElement: height property"
short-title: height
slug: Web/API/HTMLInputElement/height
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.height
---

The **`height`** property of the `HTMLInputElement` interface specifies the height of a control. It reflects the `<input>` element's [`height`](/en-US/docs/Web/HTML/Reference/Elements/input#height) attribute.

The `height` property is valid for the [`image`](/en-US/docs/Web/HTML/Reference/Elements/input/image) type only. It defines the vertical dimension of the image button, in pixels. If CSS sizing properties apply to the control, the value is the height of the content box of the rendered control, not the value of the `height` attribute. If no `height` is set and CSS does not impact the control's size, the `height` will be the intrinsic height of the image. If the image didn't load, the value will be the height of the `alt` text. The `height` will be `0` if the height is not known; if no `height` is set, CSS doesn't impact the height, the image didn't load, and either the value of the `alt` is the empty string or no `src` is set.

## Value

A number.

## Examples

```js
const inputElement = document.getElementById("imageButton");
console.log(inputElement.height);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.height`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/height#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.height`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/height#browser_compatibility>_

## See also

- `HTMLInputElement.width`
- `HTMLInputElement.src`
- `HTMLInputElement.alt`
- `HTMLButtonElement`
- `<button>`
- `<input>`
- `<img>`
- CSS `inline-size` property
- CSS `height` property
- CSS `aspect-ratio` property
- [CSS box sizing](/en-US/docs/Web/CSS/Guides/Box_sizing) module
