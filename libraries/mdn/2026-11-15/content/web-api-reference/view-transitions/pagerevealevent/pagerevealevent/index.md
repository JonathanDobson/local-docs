---
title: "PageRevealEvent: PageRevealEvent() constructor"
short-title: PageRevealEvent()
slug: Web/API/PageRevealEvent/PageRevealEvent
page-type: web-api-constructor
browser-compat: api.PageRevealEvent.PageRevealEvent
---

The **`PageRevealEvent()`** constructor creates a new
`PageRevealEvent` object instance.

## Syntax

```js-nolint
new PageRevealEvent(type, init)
```

### Parameters

- `type`
  - : A string representing the type of event. In the case of `PageRevealEvent` this is always `pagereveal`.
- `init`
  - : An object containing the following properties:
    - `viewTransition` _(optional)_
      - : A `ViewTransition` object representing the active view transition for the related navigation. Defaults to `null` if there is no active view transition.

## Examples

A developer would not use this constructor manually. A new `PageRevealEvent` object is constructed when a handler is invoked as a result of the `pagereveal` event firing.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PageRevealEvent.PageRevealEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent/PageRevealEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PageRevealEvent.PageRevealEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent/PageRevealEvent#browser_compatibility>_

## See also

- [View Transition API](/en-US/docs/Web/API/View_Transition_API)
