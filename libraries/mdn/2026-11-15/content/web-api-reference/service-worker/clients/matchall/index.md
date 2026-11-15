---
title: "Clients: matchAll() method"
short-title: matchAll()
slug: Web/API/Clients/matchAll
page-type: web-api-instance-method
browser-compat: api.Clients.matchAll
---

> **Note:** This feature is only available in Service Workers.

The **`matchAll()`** method of the `Clients`
interface returns a `Promise` for a list of service worker
`Client` objects. Include the `options` parameter to return all service worker
clients whose origin is the same as the associated service worker's origin. If options
are not included, the method returns only the service worker clients controlled by the
service worker.

## Syntax

```js-nolint
matchAll()
matchAll(options)
```

### Parameters

- `options` _(optional)_
  - : An options object allowing you to set options for the matching operation. Available
    options are:
    - `includeUncontrolled`
      - : A boolean value — if set to
        `true`, the matching operation will return all service worker clients
        who share the same origin as the current service worker. Otherwise, it returns
        only the service worker clients controlled by the current service worker. The
        default is `false`.
    - `type`
      - : Sets the type of clients you want matched. Available values
        are `"window"`, `"worker"`, `"sharedworker"`, and
        `"all"`. The default is `"window"`.

### Return value

A `Promise` that resolves to an array of `Client` objects. In
Chrome 46/Firefox 54 and later, this method returns clients in most recently focused
order, correct as per spec.

## Examples

```js
clients.matchAll(options).then((clientList) => {
  for (const client of clientList) {
    if (client.url === "index.html") {
      clients.openWindow(client);
      // or do something else involving the matching client
    }
  }
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Clients.matchAll`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Clients/matchAll#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Clients.matchAll`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Clients/matchAll#browser_compatibility>_
