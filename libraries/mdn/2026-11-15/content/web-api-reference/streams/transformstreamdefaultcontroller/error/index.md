---
title: "TransformStreamDefaultController: error() method"
short-title: error()
slug: Web/API/TransformStreamDefaultController/error
page-type: web-api-instance-method
browser-compat: api.TransformStreamDefaultController.error
---

> **Note:** This feature is available in Web Workers.

The **`error()`** method of the `TransformStreamDefaultController` interface errors both sides of the stream. Any further interactions with it will fail with the given error message, and any chunks in the queue will be discarded.

## Syntax

```js-nolint
error(reason)
```

### Parameters

- `reason`
  - : A string containing the error message to be returned on any further interaction with the stream.

### Return value

None (`undefined`).

## Examples

In this example the `error()` method is used when a chunk could not be transformed.

```js
const transformContent = {
  start() {
    /* … */
  },
  async transform(chunk, controller) {
    try {
      chunk = await applyMyTransformation(chunk);
    } catch (err) {
      controller.error(`Unable to transform chunk: ${err}`);
    }
    // …
  },
  // …
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TransformStreamDefaultController.error`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController/error#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TransformStreamDefaultController.error`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController/error#browser_compatibility>_
