---
title: "DocumentTimeline: DocumentTimeline() constructor"
short-title: DocumentTimeline()
slug: Web/API/DocumentTimeline/DocumentTimeline
page-type: web-api-constructor
browser-compat: api.DocumentTimeline.DocumentTimeline
---

The **`DocumentTimeline()`** constructor of the [Web Animations API](/en-US/docs/Web/API/Web_Animations_API) creates a new instance of the `DocumentTimeline` object associated with the active document of the current browsing context.

## Syntax

```js-nolint
new DocumentTimeline(options)
```

### Parameters

- `options` _(optional)_
  - : An object specifying options for the new timeline. The following properties are available:
    - `originTime` _(optional)_
      - : A `number` that specifies the zero time for the `DocumentTimeline`
        as a number of milliseconds relative to `Performance.timeOrigin`.
        Defaults to `0`.

## Examples

### Origin time

A `DocumentTimeline` with an `originTime` of zero counts time
starting from `Performance.timeOrigin`. This is the same behavior
as `Document.timeline`.

```js
const timeline = new DocumentTimeline();
console.log(timeline.currentTime === document.timeline.currentTime); // true
```

Setting a non-zero `originTime` will offset the `DocumentTimeline`
from `Document.timeline` by that amount:

```js
const offsetTimeline = new DocumentTimeline({ originTime: 500 });
console.log(document.timeline.currentTime - offsetTimeline.currentTime); // 500
```

A `DocumentTimeline` relative to the current moment can be constructed with:

```js
const nowTimeline = new DocumentTimeline({
  originTime: document.timeline.currentTime,
});
console.log(nowTimeline.currentTime); // 0
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.DocumentTimeline.DocumentTimeline`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline/DocumentTimeline#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.DocumentTimeline.DocumentTimeline`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline/DocumentTimeline#browser_compatibility>_

## See also

- [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)
- `AnimationTimeline`
- `DocumentTimeline`
