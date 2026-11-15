---
title: "Client: type property"
short-title: type
slug: Web/API/Client/type
page-type: web-api-instance-property
browser-compat: api.Client.type
---

> **Note:** This feature is only available in Service Workers.

The **`type`** read-only property of the `Client`
interface indicates the type of client the service worker is controlling.

## Value

A string, representing the client type. The value can be one of

- `"window"`
- `"worker"`
- `"sharedworker"`

## Examples

```js
// service worker client (e.g. a document)
function sendMessage(message) {
  return new Promise((resolve, reject) => {
    // note that this is the ServiceWorker.postMessage version
    navigator.serviceWorker.controller.postMessage(message);
    window.serviceWorker.onMessage = (e) => {
      resolve(e.data);
    };
  });
}

// controlling service worker
self.addEventListener("message", (e) => {
  // e.source is a client object
  e.source.postMessage(`Hello! Your message was: ${e.data}`);
  // Let's also post the type value back to the client
  e.source.postMessage(e.source.type);
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Client.type`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Client/type#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Client.type`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Client/type#browser_compatibility>_
