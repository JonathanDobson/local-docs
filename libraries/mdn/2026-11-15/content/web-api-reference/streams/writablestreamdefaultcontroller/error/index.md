---
title: "WritableStreamDefaultController: error() method"
short-title: error()
slug: Web/API/WritableStreamDefaultController/error
page-type: web-api-instance-method
browser-compat: api.WritableStreamDefaultController.error
---

> **Note:** This feature is available in Web Workers.

The **`error()`** method of the
`WritableStreamDefaultController` interface causes any future interactions
with the associated stream to error.

This method is rarely used, since usually it suffices to return a rejected promise from
one of the underlying sink's methods. However, it can be useful for suddenly shutting
down a stream in response to an event outside the normal lifecycle of interactions with
the underlying sink.

## Syntax

```js-nolint
error(message)
```

### Parameters

- `message`
  - : A string representing the error you want future interactions to
    fail with.

### Return value

None (`undefined`).

### Exceptions

- `TypeError`
  - : The stream you are trying to error is not a `WritableStream`.

## Examples

```js
const writableStream = new WritableStream({
  start(controller) {
    // do stuff with controller

    // error stream if necessary
    controller.error("My error is broken");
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

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WritableStreamDefaultController.error`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultController/error#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WritableStreamDefaultController.error`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultController/error#browser_compatibility>_
