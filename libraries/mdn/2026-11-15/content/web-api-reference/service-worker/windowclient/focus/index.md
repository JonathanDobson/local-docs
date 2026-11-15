---
title: "WindowClient: focus() method"
short-title: focus()
slug: Web/API/WindowClient/focus
page-type: web-api-instance-method
browser-compat: api.WindowClient.focus
---

> **Note:** This feature is only available in Service Workers.

The **`focus()`** method of the `WindowClient`
interface gives user input focus to the current client and returns a
`Promise` that resolves to the existing
`WindowClient`.

## Syntax

```js-nolint
focus()
```

### Parameters

None.

### Return value

A `Promise` that resolves to the existing `WindowClient`.

### Exceptions

- `InvalidAccessError` `DOMException`
  - : The promise is rejected with this exception if none of the windows in the app's origin have [transient activation](/en-US/docs/Web/Security/Defenses/User_activation).

## Security requirements

- At least one window in the app's origin must have [transient activation](/en-US/docs/Web/Security/Defenses/User_activation).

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
          if (client.url === "/" && "focus" in client) return client.focus();
        }
        if (clients.openWindow) return clients.openWindow("/");
      }),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WindowClient.focus`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/focus#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WindowClient.focus`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/focus#browser_compatibility>_
