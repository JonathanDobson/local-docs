---
title: "ExtendableEvent: ExtendableEvent() constructor"
short-title: ExtendableEvent()
slug: Web/API/ExtendableEvent/ExtendableEvent
page-type: web-api-constructor
browser-compat: api.ExtendableEvent.ExtendableEvent
---

> **Note:** This feature is only available in Service Workers.

The **`ExtendableEvent()`** constructor creates a new `ExtendableEvent` object.

## Syntax

```js-nolint
new ExtendableEvent(type)
new ExtendableEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event. It is case-sensitive.
- `options` _(optional)_
  - : An object that, _in addition of the properties defined in `Event()`_, can contain any custom settings
    that you want to apply to the event object.
    Currently no possible options are mandatory,
    but this has been defined for forward compatibility across the different derived events.

### Return value

A new `ExtendableEvent` object.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ExtendableEvent.ExtendableEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent/ExtendableEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ExtendableEvent.ExtendableEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ExtendableEvent/ExtendableEvent#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
