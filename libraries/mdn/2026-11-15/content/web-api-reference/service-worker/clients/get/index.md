---
title: "Clients: get() method"
short-title: get()
slug: Web/API/Clients/get
page-type: web-api-instance-method
browser-compat: api.Clients.get
---

> **Note:** This feature is only available in Service Workers.

The **`get()`** method of the
`Clients` interface gets a service worker client matching a given
`id` and returns it in a `Promise`.

## Syntax

```js-nolint
get(id)
```

### Parameters

- `id`
  - : A string representing the id of the client you want to get.

### Return value

A `Promise` that resolves to a `Client` object or
`undefined`.

## Examples

```js
self.clients.get(id).then((client) => {
  self.clients.openWindow(client.url);
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Clients.get`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Clients/get#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Clients.get`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Clients/get#browser_compatibility>_
