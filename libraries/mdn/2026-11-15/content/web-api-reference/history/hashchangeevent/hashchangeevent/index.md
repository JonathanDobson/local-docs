---
title: "HashChangeEvent: HashChangeEvent() constructor"
short-title: HashChangeEvent()
slug: Web/API/HashChangeEvent/HashChangeEvent
page-type: web-api-constructor
browser-compat: api.HashChangeEvent.HashChangeEvent
---

The **`HashChangeEvent()`** constructor creates a new `HashChangeEvent` object, that is used by the `hashchange` event fired at the `window` object when the fragment of the URL changes.

> [!NOTE]
> A web developer doesn't typically need to call this constructor, as the browser creates these objects itself when firing `hashchange` events.

## Syntax

```js-nolint
new HashChangeEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `hashchange`.
- `options` _(optional)_
  - : An object that, _in addition to the properties defined in `Event()`_, has the following properties:
    - `oldURL` _(optional)_
      - : A string containing the old URL. Its default value is the empty string (`""`).
    - `newURL` _(optional)_
      - : A string containing the new URL. Its default value is the empty string (`""`).

### Return value

A new `HashChangeEvent` object.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HashChangeEvent.HashChangeEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HashChangeEvent/HashChangeEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HashChangeEvent.HashChangeEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HashChangeEvent/HashChangeEvent#browser_compatibility>_

## See also

- `hashchange` event
