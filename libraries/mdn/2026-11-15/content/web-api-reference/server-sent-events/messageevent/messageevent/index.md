---
title: "MessageEvent: MessageEvent() constructor"
short-title: MessageEvent()
slug: Web/API/MessageEvent/MessageEvent
page-type: web-api-constructor
browser-compat: api.MessageEvent.MessageEvent
---

> **Note:** This feature is available in Web Workers.

The **`MessageEvent()`** constructor creates a new `MessageEvent` object.

## Syntax

```js-nolint
new MessageEvent(type)
new MessageEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `message`.
- `options` _(optional)_
  - : An object that, _in addition of the properties defined in `Event()`_, can have the following properties:
    - `data` _(optional)_
      - : The data you want contained in the MessageEvent.
        This can be of any data type, and will default to `null` if not specified.
    - `origin` _(optional)_
      - : A string representing the origin of the message emitter.
        This defaults to an empty string (`''`) if not specified.
    - `lastEventId` _(optional)_
      - : A string representing a unique ID for the event.
        This defaults to an empty string ("") if not specified.
    - `source` _(optional)_
      - : A `MessageEventSource` (which can be a `Window`, a `MessagePort`,
        or a `ServiceWorker` object) representing the message emitter.
        This defaults to `null` if not set.
    - `ports` _(optional)_
      - : An array of `MessagePort` objects containing all `MessagePort` objects sent with the message, in order.
        This defaults to an empty array (`[]`) if not specified.

### Return value

A new `MessageEvent` object.

## Examples

```js
const myMessage = new MessageEvent("message", {
  data: "hello",
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.MessageEvent.MessageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/MessageEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.MessageEvent.MessageEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/MessageEvent#browser_compatibility>_

## See also

- `ExtendableMessageEvent` — similar to this interface but used in interfaces that needs to give more flexibility to authors.
