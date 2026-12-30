---
title: "PageTransitionEvent: PageTransitionEvent() constructor"
short-title: PageTransitionEvent()
slug: Web/API/PageTransitionEvent/PageTransitionEvent
page-type: web-api-constructor
browser-compat: api.PageTransitionEvent.PageTransitionEvent
---

The **`PageTransitionEvent()`** constructor creates a new `PageTransitionEvent` object, that is used by the `pageshow` or `pagehide` events, fired at the `window` object when a page is loaded or unloaded.

> [!NOTE]
> A web developer doesn't typically need to call this constructor, as the browser creates these objects itself when firing `pageshow` or `pagehide` events.

## Syntax

```js-nolint
new PageTransitionEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `pageshow` or `pagehide`.
- `options` _(optional)_
  - : An object that, _in addition to the properties defined in `Event()`_, has the following property:
    - `persisted` _(optional)_
      - : A boolean indicating if the document is loading from a cache.

### Return value

A new `PageTransitionEvent` object.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PageTransitionEvent.PageTransitionEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PageTransitionEvent/PageTransitionEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PageTransitionEvent.PageTransitionEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PageTransitionEvent/PageTransitionEvent#browser_compatibility>_

## See also

- [`pageshow`](/en-US/docs/Web/API/Window/pageshow_event) event
- [`pagehide`](/en-US/docs/Web/API/Window/pagehide_event) event
