---
title: InstallEvent
slug: Web/API/InstallEvent
page-type: web-api-interface
browser-compat: api.InstallEvent
---

The parameter passed into an `install` event handler function, the `InstallEvent` interface represents an install action that is dispatched on the `ServiceWorkerGlobalScope` of a `ServiceWorker`. As a child of `ExtendableEvent`, it ensures that functional events such as `FetchEvent` are not dispatched during installation.

This interface inherits from the `ExtendableEvent` interface.

## Constructor

- `InstallEvent()`
  - : Creates a new `InstallEvent` object.

## Instance properties

_Inherits properties from its parent, `ExtendableEvent`_.

## Instance methods

_Inherits methods from its parent, `ExtendableEvent`_.

- `addRoutes()`
  - : Specifies one or more static routes, which define rules for fetching specified resources that will be used even before service worker startup.

## Examples

This code snippet is from the [service worker prefetch sample](https://github.com/GoogleChrome/samples/blob/gh-pages/service-worker/prefetch/service-worker.js) (see [prefetch running live](https://googlechrome.github.io/samples/service-worker/prefetch/).) The code calls `ExtendableEvent.waitUntil()` in `ServiceWorkerGlobalScope.oninstall` and delays treating the `ServiceWorkerRegistration.installing` worker as installed until the passed promise resolves successfully. The promise resolves when all resources have been fetched and cached, or when any exception occurs.

The code snippet also shows a best practice for versioning caches used by the service worker. Although this example has only one cache, you can use this approach for multiple caches. The code maps a shorthand identifier for a cache to a specific, versioned cache name.

> [!NOTE]
> Logging statements are visible in Google Chrome via the "Inspect" interface for the relevant service worker accessed via chrome://serviceworker-internals.

```js
const CACHE_VERSION = 1;
const CURRENT_CACHES = {
  prefetch: `prefetch-cache-v${CACHE_VERSION}`,
};

self.addEventListener("install", (event) => {
  const urlsToPrefetch = [
    "./static/pre_fetched.txt",
    "./static/pre_fetched.html",
    "https://www.chromium.org/_/rsrc/1302286216006/config/customLogo.gif",
  ];

  console.log(
    "Handling install event. Resources to pre-fetch:",
    urlsToPrefetch,
  );

  event.waitUntil(
    caches
      .open(CURRENT_CACHES["prefetch"])
      .then((cache) =>
        cache.addAll(
          urlsToPrefetch.map(
            (urlToPrefetch) => new Request(urlToPrefetch, { mode: "no-cors" }),
          ),
        ),
      )
      .then(() => {
        console.log("All resources have been fetched and cached.");
      })
      .catch((error) => {
        console.error("Pre-fetching failed:", error);
      }),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.InstallEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.InstallEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent#browser_compatibility>_

## See also

- [`install` event](/en-US/docs/Web/API/ServiceWorkerGlobalScope/install_event)
- `NotificationEvent`
- `Promise`
- [Fetch API](/en-US/docs/Web/API/Fetch_API)
