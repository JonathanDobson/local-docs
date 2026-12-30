---
title: PageTransitionEvent
slug: Web/API/PageTransitionEvent
page-type: web-api-interface
browser-compat: api.PageTransitionEvent
---

The **`PageTransitionEvent`** event object is available inside handler functions for the [`pageshow`](/en-US/docs/Web/API/Window/pageshow_event) and [`pagehide`](/en-US/docs/Web/API/Window/pagehide_event) events, fired when a document is being loaded or unloaded.

## Constructor

- `PageTransitionEvent()`
  - : Creates a new `PageTransitionEvent` object.

## Instance properties

_This interface also inherits properties from its parent, `Event`._

- `PageTransitionEvent.persisted` _(read-only)_
  - : Indicates if the document is loading from a cache.

## Example

```js
window.addEventListener("pageshow", (event) => {
  if (event.persisted) {
    alert("The page was cached by the browser");
  } else {
    alert("The page was NOT cached by the browser");
  }
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PageTransitionEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PageTransitionEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PageTransitionEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PageTransitionEvent#browser_compatibility>_

## See also

- [`pageshow`](/en-US/docs/Web/API/Window/pageshow_event) event
- [`pagehide`](/en-US/docs/Web/API/Window/pagehide_event) event
