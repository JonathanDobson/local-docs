---
title: WindowClient
slug: Web/API/WindowClient
page-type: web-api-interface
browser-compat: api.WindowClient
---

> **Note:** This feature is only available in Service Workers.

The `WindowClient` interface of the [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API) represents the scope of a service worker client that is a document in a browsing context, controlled by an active worker. The service worker client independently selects and uses a service worker for its own loading and sub-resources.

## Instance properties

_`WindowClient` inherits properties from its parent interface, `Client`._

- `WindowClient.ancestorOrigins` _(read-only)_ _(experimental)_
  - : An array of strings that indicates the ancestor origins of the browsing context represented by this `WindowClient` in reverse order.
- `WindowClient.focused` _(read-only)_
  - : A boolean that indicates whether the current client has focus.
- `WindowClient.visibilityState` _(read-only)_
  - : Indicates the visibility of the current client. This value can be one of `"hidden"` or `"visible"`.

## Instance methods

_`WindowClient` inherits methods from its parent interface, `Client`._

- `WindowClient.focus()`
  - : Gives user input focus to the current client.
- `WindowClient.navigate()`
  - : Loads a specified URL into a controlled client page.

## Example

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
            client.focus();
            break;
          }
        }
        if (clients.openWindow) return clients.openWindow("/");
      }),
  );
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WindowClient`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WindowClient`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient#browser_compatibility>_

## See also

- [Using Service Workers](/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers)
- [Service workers basic code example](https://github.com/mdn/dom-examples/tree/main/service-worker/simple-service-worker)
- [Using web workers](/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)
- [Channel Messaging API](/en-US/docs/Web/API/Channel_Messaging_API)
