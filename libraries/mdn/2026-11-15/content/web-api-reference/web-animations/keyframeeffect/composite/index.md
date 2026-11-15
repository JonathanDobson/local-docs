---
title: "KeyframeEffect: composite property"
short-title: composite
slug: Web/API/KeyframeEffect/composite
page-type: web-api-instance-property
browser-compat: api.KeyframeEffect.composite
---

The **`composite`** property of a `KeyframeEffect` resolves how an element's animation impacts its underlying property values.

## Value

To understand these values, take the example of a `keyframeEffect` value of `blur(2)` working on an underlying property value of `blur(3)`.

- `replace`
  - : The `keyframeEffect` **overrides** the underlying value it is combined with: `blur(2)` replaces `blur(3)`.
- `add`
  - : The `keyframeEffect` is **added** to the underlying value with which it is combined (aka _additive_): `blur(2) blur(3)`.
- `accumulate`
  - : The keyframeEffect is **accumulated** on to the underlying value: `blur(5)`.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.KeyframeEffect.composite`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/composite#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.KeyframeEffect.composite`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/composite#browser_compatibility>_

## See also

- [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)
- Property of `KeyframeEffect` objects
- Composite operation
