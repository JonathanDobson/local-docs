---
title: "Animation: cancel() method"
short-title: cancel()
slug: Web/API/Animation/cancel
page-type: web-api-instance-method
browser-compat: api.Animation.cancel
---

The [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)'s **`cancel()`** method of the `Animation` interface clears all `KeyframeEffect`s caused by this animation and aborts its playback.

> [!NOTE]
> When an animation is canceled, its `startTime` and `currentTime` are set to `null`.

## Syntax

```js-nolint
cancel()
```

### Parameters

None.

### Return value

None (`undefined`).

### Exceptions

This method doesn't directly throw exceptions; however, if the animation's `playState` is anything but `"idle"` when canceled, the current finished promise is rejected with a `DOMException` named `AbortError`.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Animation.cancel`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Animation.cancel`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel#browser_compatibility>_

## See also

- [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)
- `KeyframeEffect`
- `Animation`
- `Animation.playState`
- `Animation.finished` returns the promise this action will reject if the animation's `playState` is not `"idle"`.
