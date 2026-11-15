---
title: "FetchEvent: clientId property"
short-title: clientId
slug: Web/API/FetchEvent/clientId
page-type: web-api-instance-property
browser-compat: api.FetchEvent.clientId
---

> **Note:** This feature is only available in Service Workers.

The **`clientId`** read-only property of the
`FetchEvent` interface returns the id of the `Client` that the
current service worker is controlling.

The `Clients.get()` method could then be passed this ID to retrieve the
associated client.

## Value

A string that represents the client ID.

## Examples

```js
self.addEventListener("fetch", (event) => {
  console.log(event.clientId);
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FetchEvent.clientId`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/clientId#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FetchEvent.clientId`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/clientId#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
