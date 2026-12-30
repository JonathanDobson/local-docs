---
title: "TransformStreamDefaultController: terminate() method"
short-title: terminate()
slug: Web/API/TransformStreamDefaultController/terminate
page-type: web-api-instance-method
browser-compat: api.TransformStreamDefaultController.terminate
---

> **Note:** This feature is available in Web Workers.

The **`terminate()`** method of the `TransformStreamDefaultController` interface closes the readable side and errors the writable side of the stream.

## Syntax

```js-nolint
terminate()
```

### Parameters

None.

### Return value

None (`undefined`).

## Examples

In the below example the `terminate()` method is called on a `TransformStreamDefaultController`.

```js
controller.terminate();
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.TransformStreamDefaultController.terminate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController/terminate#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.TransformStreamDefaultController.terminate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController/terminate#browser_compatibility>_
