---
title: "PushEvent: PushEvent() constructor"
short-title: PushEvent()
slug: Web/API/PushEvent/PushEvent
page-type: web-api-constructor
browser-compat: api.PushEvent.PushEvent
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`PushEvent()`** constructor creates a new
`PushEvent` object. Note that this constructor is exposed only to a
service worker context.

## Syntax

```js-nolint
new PushEvent(type)
new PushEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `push` or `pushsubscriptionchange`.
- `options` _(optional)_
  - : An object that, _in addition of the properties defined in `ExtendableEvent()`_, can have the following properties:
    - `data`
      - : The data you want the `PushEvent` to contain, if any.
        When the constructor is invoked, the `PushEvent.data` property of the resulting object will be set
        to a new `PushMessageData` object containing these bytes.

### Return value

A new `PushEvent` object.

## Examples

```js
const dataInit = {
  data: "Some sample text",
};

const myPushEvent = new PushEvent("push", dataInit);

myPushEvent.data.text(); // should return 'Some sample text'
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushEvent.PushEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushEvent/PushEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushEvent.PushEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushEvent/PushEvent#browser_compatibility>_

## See also

- [Push API](/en-US/docs/Web/API/Push_API)
- [Service Worker API](/en-US/docs/Web/API/Service_Worker_API)
