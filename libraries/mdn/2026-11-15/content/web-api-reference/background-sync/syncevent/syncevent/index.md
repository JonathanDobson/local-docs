---
title: "SyncEvent: SyncEvent() constructor"
short-title: SyncEvent()
slug: Web/API/SyncEvent/SyncEvent
page-type: web-api-constructor
browser-compat: api.SyncEvent.SyncEvent
---

> **Note:** This feature is only available in Service Workers.

The **`SyncEvent()`** constructor creates a new `SyncEvent` object.

## Syntax

```js-nolint
new SyncEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `sync`.
- `options`
  - : An object that, in addition to the properties defined in `ExtendableEvent()`, can have the following properties:
    - `tag`
      - : A developer-defined unique identifier for this `SyncEvent`.
    - `lastChance` _(optional)_
      - : A boolean value indicating that the user agent will not make further synchronization attempts after the current attempt.
        It defaults to `false`.

### Return value

A new `SyncEvent` object.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.SyncEvent.SyncEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SyncEvent/SyncEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.SyncEvent.SyncEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SyncEvent/SyncEvent#browser_compatibility>_
