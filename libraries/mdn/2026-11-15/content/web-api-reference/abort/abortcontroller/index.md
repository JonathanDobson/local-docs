---
title: AbortController
slug: Web/API/AbortController
page-type: web-api-interface
browser-compat: api.AbortController
---

> **Note:** This feature is available in Web Workers.

The **`AbortController`** interface represents a controller object that allows you to abort one or more Web requests as and when desired.

You can create a new `AbortController` object using the `AbortController()` constructor. Communicating with an asynchronous operation is done using an `AbortSignal` object.

## Constructor

- `AbortController()`
  - : Creates a new `AbortController` object instance.

## Instance properties

- `AbortController.signal` _(read-only)_
  - : Returns an `AbortSignal` object instance, which can be used to communicate with, or to abort, an asynchronous operation.

## Instance methods

- `AbortController.abort()`
  - : Aborts an asynchronous operation before it has completed. This is able to abort [fetch requests](/en-US/docs/Web/API/Window/fetch), consumption of any response bodies, and streams.

## Examples

See the [`AbortSignal` page](/en-US/docs/Web/API/AbortSignal#examples) for usage examples.

You can find a [full working example on GitHub](https://github.com/mdn/dom-examples/tree/main/abort-api); you can also see it [running live](https://mdn.github.io/dom-examples/abort-api/).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.AbortController`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AbortController#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.AbortController`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AbortController#browser_compatibility>_

## See also

- [Fetch API](/en-US/docs/Web/API/Fetch_API)
- [Abortable Fetch](https://developer.chrome.com/blog/abortable-fetch/) by Jake Archibald
