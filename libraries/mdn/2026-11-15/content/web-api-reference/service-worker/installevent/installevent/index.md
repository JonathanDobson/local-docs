---
title: "InstallEvent: InstallEvent() constructor"
short-title: InstallEvent()
slug: Web/API/InstallEvent/InstallEvent
page-type: web-api-constructor
browser-compat: api.InstallEvent.InstallEvent
---

The **`InstallEvent()`** constructor creates a new `InstallEvent` object.

## Syntax

```js-nolint
new InstallEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `install`.
- `options` _(optional)_
  - : An object that, _in addition of the properties defined in `Event()`_, can contain any custom settings that you want to apply to the event object. Currently no possible options are mandatory, but this has been defined for forward compatibility.

### Return value

A new `InstallEvent` object.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.InstallEvent.InstallEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent/InstallEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.InstallEvent.InstallEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/InstallEvent/InstallEvent#browser_compatibility>_

## See also

- `Promise`
- [Fetch API](/en-US/docs/Web/API/Fetch_API)
