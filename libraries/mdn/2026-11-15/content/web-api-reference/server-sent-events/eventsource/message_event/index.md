---
title: "EventSource: message event"
short-title: message
slug: Web/API/EventSource/message_event
page-type: web-api-event
browser-compat: api.EventSource.message_event
---

> **Note:** This feature is available in Web Workers.

The **`message`** event of the `EventSource` interface is fired when data is received through an event source.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in `addEventListener()`:

```js-nolint
addEventListener("message", (event) => { })
```

Alternatively, assign to the [event handler property](/en-US/docs/Web/API/Document_Object_Model/Events#using_onevent_properties) of the interface:

```js-nolint
onmessage = (event) => { }
```

## Event type

A `MessageEvent`. Inherits from `Event`.

## Examples

In this basic example, an `EventSource` is created to receive events from the server; a page with the name `sse.php` is responsible for generating the events.

```js
const evtSource = new EventSource("sse.php");
const eventList = document.querySelector("ul");

evtSource.addEventListener("message", (e) => {
  const newElement = document.createElement("li");

  newElement.textContent = `message: ${e.data}`;
  eventList.appendChild(newElement);
});
```

### Using the `onmessage` event handler property

You can also use the `onmessage` event handler property (but note that this replaces other event listeners added using `onmessage`, if any):

```js
evtSource.onmessage = (e) => {
  const newElement = document.createElement("li");

  newElement.textContent = `message: ${e.data}`;
  eventList.appendChild(newElement);
};
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.EventSource.message_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/message_event#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.EventSource.message_event`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/message_event#browser_compatibility>_

## See also

- [Using server-sent events](/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
- [`open`](/en-US/docs/Web/API/EventSource/open_event)
- [`error`](/en-US/docs/Web/API/EventSource/error_event)
