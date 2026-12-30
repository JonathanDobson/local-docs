---
title: "EventSource: EventSource() constructor"
short-title: EventSource()
slug: Web/API/EventSource/EventSource
page-type: web-api-constructor
browser-compat: api.EventSource.EventSource
---

> **Note:** This feature is available in Web Workers.

The **`EventSource()`**
constructor returns a newly-created `EventSource`, which represents a
remote resource.

## Syntax

```js-nolint
new EventSource(url)
new EventSource(url, options)
```

### Parameters

- `url`
  - : A string that represents the location of the remote resource
    serving the events/messages.
- `options` _(optional)_
  - : Provides options to configure the new connection. The possible entries are:
    - `withCredentials` _(optional)_
      - : A boolean value, defaulting to `false`, indicating
        if CORS should be set to `include` credentials.

## Examples

```js
const evtSource = new EventSource("sse.php");
const eventList = document.querySelector("ul");

evtSource.onmessage = (e) => {
  const newElement = document.createElement("li");

  newElement.textContent = `message: ${e.data}`;
  eventList.appendChild(newElement);
};
```

> [!NOTE]
> You can find a full example on GitHub — see [Simple SSE demo using PHP](https://github.com/mdn/dom-examples/tree/main/server-sent-events).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.EventSource.EventSource`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/EventSource#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.EventSource.EventSource`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/EventSource/EventSource#browser_compatibility>_

## See also

- `EventSource`
