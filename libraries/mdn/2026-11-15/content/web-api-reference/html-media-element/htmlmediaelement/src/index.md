---
title: "HTMLMediaElement: src property"
short-title: src
slug: Web/API/HTMLMediaElement/src
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.src
---

The **`HTMLMediaElement.src`** property reflects the value of
the HTML media element's `src` attribute, which indicates the URL of a media
resource to use in the element.

> [!NOTE]
> The best way to know the URL of the media resource currently
> in active use in this element is to look at the value of the
> `currentSrc` attribute, which also takes
> into account selection of a best or preferred media resource from a list provided in
> an `HTMLSourceElement` (which represents a `<source>`
> element).

## Value

A string containing the URL of a media resource to use in the
element; this property reflects the value of the HTML element's `src`
attribute.

## Examples

```js
const obj = document.createElement("video");
console.log(obj.src); // ""
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.src`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/src#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.src`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/src#browser_compatibility>_

## See also

- `HTMLMediaElement`: Interface used to define the `HTMLMediaElement.src` property
