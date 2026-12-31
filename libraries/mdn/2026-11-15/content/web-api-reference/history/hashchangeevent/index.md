---
title: HashChangeEvent
slug: Web/API/HashChangeEvent
page-type: web-api-interface
browser-compat: api.HashChangeEvent
---

The **`HashChangeEvent`** interface represents events that fire when the fragment identifier of the URL has changed.

The fragment identifier is the part of the URL that follows (and includes) the `#` symbol.

## Constructor

- `HashChangeEvent()`
  - : Creates a new `HashChangeEvent` object.

## Instance properties

_This interface also inherits the properties of its parent, `Event`._

- `HashChangeEvent.newURL` _(read-only)_
  - : The new URL to which the window is navigating.
- `HashChangeEvent.oldURL` _(read-only)_
  - : The previous URL from which the window was navigated.

## Instance methods

_This interface has no methods of its own, but inherits the methods of its parent, `Event`._

## Examples

### Basic example

```js
function locationHashChanged() {
  if (location.hash === "#some-cool-feature") {
    someCoolFeature();
  }
}

window.addEventListener("hashchange", locationHashChanged);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HashChangeEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HashChangeEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HashChangeEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HashChangeEvent#browser_compatibility>_

## Related events

- `hashchange`
- `popstate`
