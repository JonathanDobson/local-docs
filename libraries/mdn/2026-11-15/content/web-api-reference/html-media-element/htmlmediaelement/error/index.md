---
title: "HTMLMediaElement: error property"
short-title: error
slug: Web/API/HTMLMediaElement/error
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.error
---

The **`error`** read-only property of the `HTMLMediaElement` interface is the `MediaError` object for the most recent error, or `null` if there has not been an error. When an `error` event is received by the element, you can determine details about what happened by examining this object.

## Value

A `MediaError` object describing the most recent error to occur on the
media element or `null` if no errors have occurred.

## Examples

This example establishes a video element and adds an error handler to it; the error
handler logs the details to console.

```js
const videoElement = document.createElement("video");
videoElement.onerror = () => {
  console.error(
    `Error ${videoElement.error.code}; details: ${videoElement.error.message}`,
  );
};
videoElement.src = "https://example.com/bogusvideo.mp4";
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.error`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/error#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.error`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/error#browser_compatibility>_

## See also

- `HTMLMediaElement`: Interface used to define the `HTMLMediaElement.error` property
- `<audio>` and `<video>`
