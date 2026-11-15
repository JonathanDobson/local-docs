---
title: Client
slug: Web/API/Client
page-type: web-api-interface
browser-compat: api.Client
---

> **Note:** This feature is only available in Service Workers.

The `Client` interface represents an executable context such as a `Worker`, or a `SharedWorker`. `Window` clients are represented by the more-specific `WindowClient`. You can get `Client`/`WindowClient` objects from methods such as `Clients.matchAll()` and `Clients.get()`.

## Instance properties

- `Client.frameType` _(read-only)_
  - : The client's frame type as a string. It can be `"auxiliary"`, `"top-level"`, `"nested"`, or `"none"`.
- `Client.id` _(read-only)_
  - : The universally unique identifier of the client as a string.
- `Client.type` _(read-only)_
  - : The client's type as a string. It can be `"window"`, `"worker"`, or `"sharedworker"`.
- `Client.url` _(read-only)_
  - : The URL of the client as a string.

## Instance methods

- `Client.postMessage()`
  - : Sends a message to the client.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Client`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Client#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Client`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Client#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
