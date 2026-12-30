---
title: "Window: offline event"
short-title: offline
slug: Web/API/Window/offline_event
page-type: web-api-event
browser-compat: api.Window.offline_event
---

The **`offline`** event of the `Window` interface is fired when the browser has lost access to the network and the value of `Navigator.onLine` switches to `false`.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("offline", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onoffline = (event) => { }
```

## Event type

A generic `Event`.

## Event handler aliases

In addition to the `Window` interface, the event handler property `onoffline` is also available on the following targets:

- `HTMLBodyElement`
- `HTMLFrameSetElement`
- `SVGSVGElement`

## Examples

```js
// addEventListener version
window.addEventListener("offline", (event) => {
  console.log("The network connection has been lost.");
});

// onoffline version (but note that this replaces other event listeners
// added using onoffline, if any)
window.onoffline = (event) => {
  console.log("The network connection has been lost.");
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Window.offline_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Window/offline_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Window.offline_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Window/offline_event#browser_compatibility>_

## See also

- [`online`](/en-US/docs/Web/API/Window/online_event)
