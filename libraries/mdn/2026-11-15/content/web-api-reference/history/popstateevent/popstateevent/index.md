---
title: "PopStateEvent: PopStateEvent() constructor"
short-title: PopStateEvent()
slug: Web/API/PopStateEvent/PopStateEvent
page-type: web-api-constructor
browser-compat: api.PopStateEvent.PopStateEvent
---

The **`PopStateEvent()`** constructor creates a new `PopStateEvent` object.

> [!NOTE]
> A web developer doesn't typically need to call this constructor, as the browser creates these objects itself when firing `popstate` events.

## Syntax

```js-nolint
new PopStateEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `popstate`.
- `options` _(optional)_
  - : An object that, _in addition to the properties defined in `Event()`_, has the following property:
    - `state` _(optional)_
      - : An object representing the state. Practically it is a value provided by the call to `history.pushState()` or `history.replaceState()`. If not set, it defaults to `null`.

### Return value

A new `PopStateEvent` object.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PopStateEvent.PopStateEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent/PopStateEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PopStateEvent.PopStateEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent/PopStateEvent#browser_compatibility>_

## See also

- `history.pushState()`
- `history.replaceState()`
- `popstate` event
