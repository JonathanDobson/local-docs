---
title: "FetchEvent: handled property"
short-title: handled
slug: Web/API/FetchEvent/handled
page-type: web-api-instance-property
browser-compat: api.FetchEvent.handled
---

> **Note:** This feature is only available in Service Workers.

The **`handled`** read-only property of the `FetchEvent` interface returns a promise indicating if the event has been handled by the fetch algorithm or not. This property allows executing code after the browser has consumed a response, and is usually used together with the `waitUntil()` method.

## Value

A `Promise` that is pending while the event has not been handled, and fulfilled once it has.

## Examples

```js
addEventListener("fetch", (event) => {
  event.respondWith(
    (async function () {
      const response = await doCalculateAResponse(event.request);

      event.waitUntil(
        (async function () {
          await doSomeAsyncStuff(); // optional

          // Wait for the event to be consumed by the browser
          await event.handled;

          return doFinalStuff(); // Finalize AFTER the event has been consumed
        })(),
      );

      return response;
    })(),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FetchEvent.handled`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/handled#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FetchEvent.handled`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/handled#browser_compatibility>_

## See also

- `ExtendableEvent.waitUntil()`
