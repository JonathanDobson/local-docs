---
title: WritableStreamDefaultController
slug: Web/API/WritableStreamDefaultController
page-type: web-api-interface
browser-compat: api.WritableStreamDefaultController
---

> **Note:** This feature is available in Web Workers.

The **`WritableStreamDefaultController`** interface of the [Streams API](/en-US/docs/Web/API/Streams_API) represents a controller allowing control of a `WritableStream`'s state. When constructing a `WritableStream`, the underlying sink is given a corresponding `WritableStreamDefaultController` instance to manipulate.

## Constructor

None. `WritableStreamDefaultController` instances are created automatically during `WritableStream` construction.

## Instance properties

- `WritableStreamDefaultController.signal` _(read-only)_
  - : Returns the `AbortSignal` associated with the controller.

## Instance methods

- `WritableStreamDefaultController.error()`
  - : Causes any future interactions with the associated stream to error.

## Examples

```js
const writableStream = new WritableStream({
  start(controller) {
    // do stuff with controller

    // error stream if necessary
    controller.error("My stream is broken");
  },
  write(chunk, controller) {
    // …
  },
  close() {
    // …
  },
  abort(err) {
    // …
  },
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WritableStreamDefaultController`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultController#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WritableStreamDefaultController`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultController#browser_compatibility>_
