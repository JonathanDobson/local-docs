---
title: "ExtendableMessageEvent: ExtendableMessageEvent() constructor"
short-title: ExtendableMessageEvent()
slug: Web/API/ExtendableMessageEvent/ExtendableMessageEvent
page-type: web-api-constructor
browser-compat: api.ExtendableMessageEvent.ExtendableMessageEvent
---

> **Note:** This feature is only available in Service Workers.

The **`ExtendableMessageEvent()`** constructor creates a new `ExtendableMessageEvent` object.

## Syntax

```js-nolint
new ExtendableMessageEvent(type)
new ExtendableMessageEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `messageerror` or `message`.
- `options` _(optional)_
  - : An object that, _in addition of the properties defined in `ExtendableEvent()`_, can have the following properties:
    - `data` _(optional)_
      - : The event's data; this can be any data type. It defaults to `null`.
    - `origin` _(optional)_
      - : A string that defines the origin of the corresponding service worker's environment settings object.
        It defaults to `""`.
    - `lastEventId` _(optional)_
      - : A string that defines the last event ID of the event source. It defaults to `""`.
    - `source` _(optional)_
      - : The `Client`, `ServiceWorker` or `MessagePort` that sent the message.
        It defaults to `null`.
    - `ports` _(optional)_
      - : An array containing the `MessagePort` objects connected to the channel sending the message.
        It defaults to an empty array.

### Return value

A new `ExtendableMessageEvent` object.

## Examples

```js
const options = {
  data: "hello message",
  source: MessagePortReference,
  ports: MessagePortListReference,
};

const myEME = new ExtendableMessageEvent("message", init);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ExtendableMessageEvent.ExtendableMessageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/ExtendableMessageEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ExtendableMessageEvent.ExtendableMessageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ExtendableMessageEvent/ExtendableMessageEvent#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Channel Messaging](/en-US/docs/Web/API/Channel_Messaging_API)
