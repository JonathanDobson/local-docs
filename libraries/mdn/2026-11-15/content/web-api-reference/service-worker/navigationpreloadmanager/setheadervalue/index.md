---
title: "NavigationPreloadManager: setHeaderValue() method"
short-title: setHeaderValue()
slug: Web/API/NavigationPreloadManager/setHeaderValue
page-type: web-api-instance-method
browser-compat: api.NavigationPreloadManager.setHeaderValue
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`setHeaderValue()`** method of the `NavigationPreloadManager` interface sets the value of the `Service-Worker-Navigation-Preload` header that will be sent with requests resulting from a `fetch()` operation made during service worker navigation preloading.
It returns an empty `Promise` that resolves with `undefined`.

The presence of the `Service-Worker-Navigation-Preload` header in preloading requests allows servers to configure the returned resource differently for preloading fetch requests than from normal fetch requests.
The default directive is set to `true`: this method allows the possibility of configuring multiple different responses to preload requests.

> [!NOTE]
> If a different response may result from setting this header, the server must set `Vary: Service-Worker-Navigation-Preload` to ensure that the different responses are cached.

## Syntax

```js-nolint
setHeaderValue(value)
```

### Parameters

- `value`
  - : An arbitrary string value, which the target server uses to determine what should be returned for the requested resource.

### Return value

A `Promise` that resolves with `undefined`.

### Exceptions

- `InvalidStateError` `DOMException`
  - : There is no active worker associated with the registration to which this `NavigationPreloadManager` belongs.

## Examples

The code below demonstrates how the value might be set.

```js
navigator.serviceWorker.ready
  .then((registration) =>
    registration.navigationPreload.setHeaderValue(newValue),
  )
  .then(() => console.log("Done!"))
  .catch((e) =>
    console.error(`NavigationPreloadManager not supported: ${e.message}`),
  );
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.NavigationPreloadManager.setHeaderValue`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/setHeaderValue#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.NavigationPreloadManager.setHeaderValue`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/NavigationPreloadManager/setHeaderValue#browser_compatibility>_
