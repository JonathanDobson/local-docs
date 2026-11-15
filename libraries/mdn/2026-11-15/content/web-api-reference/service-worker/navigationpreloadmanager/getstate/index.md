---
title: "NavigationPreloadManager: getState() method"
short-title: getState()
slug: Web/API/NavigationPreloadManager/getState
page-type: web-api-instance-method
browser-compat: api.NavigationPreloadManager.getState
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`getState()`** method of the `NavigationPreloadManager` interface returns a `Promise` that resolves to an object with properties that indicate whether preload is enabled and what value will be sent in the `Service-Worker-Navigation-Preload` HTTP header.

## Syntax

```js-nolint
getState()
```

### Parameters

None.

### Return value

A `Promise` that resolves with an object that has the following properties:

- `enabled`
  - : `true` if preloading is enabled, and `false` otherwise.
- `headerValue`
  - : A string containing the value that will be sent in the `Service-Worker-Navigation-Preload` HTTP header following a preloading `fetch()`.
    This defaults to `true` unless the value was changed using `NavigationPreloadManager.setHeaderValue()`.

### Exceptions

- `InvalidStateError` `DOMException`
  - : There is no active worker associated with the registration to which this `NavigationPreloadManager` belongs.

## Examples

The code below shows a request for the current state, made once the service worker is ready.

```js
navigator.serviceWorker.ready
  .then((registration) => registration.navigationPreload.getState())
  .then((state) => {
    console.log(state.enabled); // boolean
    console.log(state.headerValue); // string
  })
  .catch((e) =>
    console.error(`NavigationPreloadManager not supported: ${e.message}`),
  );
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.NavigationPreloadManager.getState`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/getState#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.NavigationPreloadManager.getState`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/getState#browser_compatibility>_
