---
title: "WindowClient: focused property"
short-title: focused
slug: Web/API/WindowClient/focused
page-type: web-api-instance-property
browser-compat: api.WindowClient.focused
---

> **Note:** This feature is only available in Service Workers.

The **`focused`** read-only property of the
`WindowClient` interface is a boolean value that indicates whether
the current client has focus.

## Value

A boolean value.

## Examples

```js
self.addEventListener("notificationclick", (event) => {
  console.log("On notification click: ", event.notification.tag);
  event.notification.close();

  // This looks to see if the current is already open and
  // focuses if it is
  event.waitUntil(
    clients
      .matchAll({
        type: "window",
      })
      .then((clientList) => {
        for (const client of clientList) {
          if (client.url === "/" && "focus" in client) {
            if (!client.focused) return client.focus();
          }
        }

        if (clients.openWindow) return clients.openWindow("/");
      }),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WindowClient.focused`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/focused#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WindowClient.focused`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/focused#browser_compatibility>_
