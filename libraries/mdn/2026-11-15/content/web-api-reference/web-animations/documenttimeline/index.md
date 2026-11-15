---
title: DocumentTimeline
slug: Web/API/DocumentTimeline
page-type: web-api-interface
browser-compat: api.DocumentTimeline
---

The **`DocumentTimeline`** interface of the [Web Animations API](/en-US/docs/Web/API/Web_Animations_API) represents animation timelines, including the default document timeline (accessed via `Document.timeline`).

## Constructor

- `DocumentTimeline()`
  - : Creates a new `DocumentTimeline` object associated with the active document of the current browsing context.

## Instance properties

_This interface inherits its property from its parent, `AnimationTimeline`._

- `AnimationTimeline.currentTime` _(read-only)_
  - : Returns the time value in milliseconds for this timeline or `null` if it is inactive.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.DocumentTimeline`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.DocumentTimeline`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline#browser_compatibility>_

## See also

- [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)
- `AnimationTimeline`
- `AnimationTimeline.currentTime`
- `Document.timeline`
- `DocumentTimeline()`
