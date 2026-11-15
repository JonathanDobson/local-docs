---
title: "Request: isReloadNavigation property"
short-title: isReloadNavigation
slug: Web/API/Request/isReloadNavigation
page-type: web-api-instance-property
status:
  - experimental
browser-compat: api.Request.isReloadNavigation
---

> **Note:** This feature is available in Web Workers.

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The **`isReloadNavigation`** read-only property of the `Request` interface is a boolean indicating whether the request is a user-triggered reload.

A user-triggered reload can be triggered via a browser control, such as pressing <kbd>Cmd</kbd>/<kbd>Ctrl</kbd> + <kbd>R</kbd> or clicking the browser's reload button, or programmatically (for example, by calling `Location.reload()`, `History.go(0)`, or `Navigation.reload()`).

This property is primarily used within service worker `fetch` event handlers to respond appropriately to reload requests versus non-reload requests.
For example, a reload request indicates that the user expects current data, so it should prefer content from the server over that from a cache.

## Value

A boolean value.

## Examples

### Basic usage

The following example can be used inside a service worker script to check for reloads and respond appropriately.

Inside a `fetch` event handler, we first check whether the event's `Request.mode` is `navigate` and `isReloadNavigation` properties are `true`. If so, this is a reload navigation; we therefore fetch the page from the network to provide an updated version. If that fails, we try retrieving the page from the `Cache` as a fallback.

If the navigation is not a reload navigation, we try retrieving the page from the `Cache` first, and only fetch from the network if a cached version of the page is not found.

```js
self.addEventListener("fetch", (event) => {
  if (event.request.mode === "navigate" && event.request.isReloadNavigation) {
    event.respondWith(
      fetch(event.request).catch(() => caches.match(event.request)),
    );
  } else {
    event.respondWith(
      caches
        .match(event.request)
        .then((cached) => cached || fetch(event.request)),
    );
  }
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Request.isReloadNavigation`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/isReloadNavigation#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Request.isReloadNavigation`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Request/isReloadNavigation#browser_compatibility>_

## See also

- Navigation API
