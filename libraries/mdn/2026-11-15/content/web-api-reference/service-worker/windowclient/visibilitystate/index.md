---
title: "WindowClient: visibilityState property"
short-title: visibilityState
slug: Web/API/WindowClient/visibilityState
page-type: web-api-instance-property
browser-compat: api.WindowClient.visibilityState
---

> **Note:** This feature is only available in Service Workers.

The **`visibilityState`** read-only property of the
`WindowClient` interface indicates the visibility of the current client.
This value can be one of `"hidden"`, `"visible"`, or
`"prerender"`.

## Value

A string (See `Document.visibilityState` for values).

## Examples

```js
event.waitUntil(
  clients
    .matchAll({
      type: "window",
    })
    .then((clientList) => {
      for (const client of clientList) {
        if (client.url === "/" && "focus" in client) {
          if (client.visibilityState === "hidden") return client.focus();
        }
      }
      if (clients.openWindow) {
        return clients.openWindow("/");
      }
    }),
);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WindowClient.visibilityState`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/visibilityState#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WindowClient.visibilityState`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/visibilityState#browser_compatibility>_
