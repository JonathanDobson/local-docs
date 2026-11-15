---
title: "Animation: cancel event"
short-title: cancel
slug: Web/API/Animation/cancel_event
page-type: web-api-event
browser-compat: api.Animation.cancel_event
---

The **`cancel`** event of the `Animation` interface is fired when the `Animation.cancel()` method is called or when the animation enters the `"idle"` play state from another state, such as when the animation is removed from an element before it finishes playing.

> [!NOTE]
> Creating a new animation that is initially idle does not trigger a `cancel` event on the new animation.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("cancel", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
oncancel = (event) => { }
```

## Event type

An `AnimationPlaybackEvent`. Inherits from `Event`.

## Examples

If this animation is canceled, remove its element.

```js
animation.oncancel = (event) => {
  animation.effect.target.remove();
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Animation.cancel_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Animation.cancel_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel_event#browser_compatibility>_

## See also

- [Web Animations API](/en-US/docs/Web/API/Web_Animations_API)
- `Animation`
