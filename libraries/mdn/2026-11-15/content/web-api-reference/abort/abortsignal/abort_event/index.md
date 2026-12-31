---
title: "AbortSignal: abort event"
short-title: abort
slug: Web/API/AbortSignal/abort_event
page-type: web-api-event
browser-compat: api.AbortSignal.abort_event
---

> **Note:** This feature is available in Web Workers.

The **`abort`** event of the `AbortSignal` is fired when the associated request is aborted, i.e., using `AbortController.abort()`.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("abort", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onabort = (event) => { }
```

## Event type

A generic `Event` with no added properties.

## Examples

In the following snippets, we create a new `AbortController` object, and get its `AbortSignal` (available using the `signal` property). Later on we check whether or not the signal has been aborted using an event handler property,

You can detect the `abort` event using an [`addEventListener`](/en-US/docs/Web/API/EventTarget/addEventListener) method:

```js
const controller = new AbortController();
const signal = controller.signal;

signal.addEventListener("abort", () => {
  console.log("Request aborted");
});
```

Or use the `onabort` event handler property (but note that this replaces other event listeners added using `onabort`, if any):

```js
const controller = new AbortController();
const signal = controller.signal;

signal.onabort = () => {
  console.log("Request aborted");
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.AbortSignal.abort_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/abort_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.AbortSignal.abort_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/abort_event#browser_compatibility>_
