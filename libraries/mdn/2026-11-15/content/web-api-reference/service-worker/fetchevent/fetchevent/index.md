---
title: "FetchEvent: FetchEvent() constructor"
short-title: FetchEvent()
slug: Web/API/FetchEvent/FetchEvent
page-type: web-api-constructor
browser-compat: api.FetchEvent.FetchEvent
---

> **Note:** This feature is only available in Service Workers.

The **`FetchEvent()`** constructor creates a new `FetchEvent` object.

## Syntax

```js-nolint
new FetchEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `fetch`.
- `options`
  - : An object that, _in addition of the properties defined in `ExtendableEvent()`_, can have the following properties:
    - `request`
      - : The `Request` object that would have triggered the event handler.
    - `preloadResponse`
      - : A `Promise` which returns a previously-loaded response to the client.
    - `clientId` _(optional)_
      - : The `Client` that the current service worker is controlling. It defaults to `""`.
    - `isReload` _(deprecated)_ _(optional)_
      - : A boolean value that signifies whether the page was reloaded or not when
        the event was dispatched. `true` if yes, and `false` if not.
        Typically, pressing the refresh button in a browser is a reload, while clicking a
        link and pressing the back button is not. If not present, it defaults to
        `false`.
    - `resultingClientId` _(optional)_
      - : A string containing the new `clientId` if the client changes as a result of the page load. It defaults to `""`
    - `handled`
      - : A _pending_ promise that will be fulfilled once the event has been handled.

### Return value

A new `FetchEvent` object.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FetchEvent.FetchEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/FetchEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FetchEvent.FetchEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FetchEvent/FetchEvent#browser_compatibility>_

## See also

- `Promise`
- [Fetch API](/en-US/docs/Web/API/Fetch_API)
