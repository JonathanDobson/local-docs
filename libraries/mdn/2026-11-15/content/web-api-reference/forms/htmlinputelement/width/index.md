---
title: "HTMLInputElement: width property"
short-title: width
slug: Web/API/HTMLInputElement/width
page-type: web-api-instance-property
browser-compat: api.HTMLInputElement.width
---

The **`width`** property of the `HTMLInputElement` interface specifies the width of a control. It reflects the `<input>` element's [`width`](/en-US/docs/Web/HTML/Reference/Elements/input#width) attribute.

The `width` property is valid for the [`image`](/en-US/docs/Web/HTML/Reference/Elements/input/image) type only. It defines the preferred horizontal size of the image button, in pixels. The property value is the width of the [content-box](/en-US/docs/Web/CSS/Reference/Values/box-edge#content-box) of the rendered button. CSS box model properties impacting the size of the control take precedence.

If no `width` is set and no CSS width properties impact the control, the `width` will be the intrinsic width of the image. If the image didn't load, the value will be the maximum intrinsic width of the `alt` text. The `width` will be `0` if the width is not known; if no `width` is set, no CSS dimensions apply, no image loaded, and either the value of the `alt` is the empty string or no `src` is set.

## Value

A number.

## Examples

```js
const inputElement = document.getElementById("imageButton");
console.log(inputElement.width);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLInputElement.width`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/width#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLInputElement.width`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/width#browser_compatibility>_

## See also

- `HTMLInputElement.height`
- `HTMLInputElement.src`
- `HTMLInputElement.alt`
- `HTMLButtonElement`
- `<button>`
- `<input>`
- `<img>`
- CSS `inline-size` property
- CSS `width` property
- CSS `aspect-ratio` property
- [CSS box sizing](/en-US/docs/Web/CSS/Guides/Box_sizing) module
