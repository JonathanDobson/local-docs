---
title: PopStateEvent
slug: Web/API/PopStateEvent
page-type: web-api-interface
browser-compat: api.PopStateEvent
---

**`PopStateEvent`** is an interface for the `popstate` event.

A `popstate` event is dispatched to the window every time the active history
entry changes between two history entries for the same document. If the history entry
being activated was created by a call to `history.pushState()` or was
affected by a call to `history.replaceState()`, the `popstate`
event's `state` property contains a copy of the history entry's state object.

## Constructor

- `PopStateEvent()`
  - : Creates a new `PopStateEvent` object.

## Instance properties

_This interface also inherits the properties of its parent, `Event`._

- `PopStateEvent.state` _(read-only)_
  - : Returns a copy of the information that was provided to `pushState()` or `replaceState()`.
- `hasUAVisualTransition` _(read-only)_
  - : Returns `true` if the user agent performed a visual transition for this navigation before dispatching this event, or `false` otherwise.

## Instance methods

_This interface has no methods of its own, but inherits the methods of its parent, `Event`._

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PopStateEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PopStateEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PopStateEvent#browser_compatibility>_

## See also

- [`popstate`](/en-US/docs/Web/API/Window/popstate_event) event
- [`hashchange`](/en-US/docs/Web/API/Window/hashchange_event) event
