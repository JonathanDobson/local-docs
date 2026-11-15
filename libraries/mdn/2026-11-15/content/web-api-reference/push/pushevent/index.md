---
title: PushEvent
slug: Web/API/PushEvent
page-type: web-api-interface
browser-compat: api.PushEvent
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is only available in Service Workers.

The **`PushEvent`** interface of the [Push API](/en-US/docs/Web/API/Push_API) represents a push message that has been received. This event is sent to the [global scope](/en-US/docs/Web/API/ServiceWorkerGlobalScope) of a `ServiceWorker`. It contains the information sent from an application server to a `PushSubscription`.

## Constructor

- `PushEvent()`
  - : Creates a new `PushEvent` object.

## Instance properties

_Inherits properties from its parent, `ExtendableEvent`. Additional properties:_

- `PushEvent.data` _(read-only)_
  - : Returns a reference to a `PushMessageData` object containing data sent to the `PushSubscription`.

## Instance methods

_Inherits methods from its parent, `ExtendableEvent`_.

## Examples

The following example takes data from a `PushEvent` and displays it on all of the service worker's clients.

```js
self.addEventListener("push", (event) => {
  if (!(self.Notification && self.Notification.permission === "granted")) {
    return;
  }

  const data = event.data?.json() ?? {};
  const title = data.title || "Something Has Happened";
  const message =
    data.message || "Here's something you might want to check out.";
  const icon = "images/new-notification.png";

  const notification = new self.Notification(title, {
    body: message,
    tag: "simple-push-demo-notification",
    icon,
  });

  notification.addEventListener("click", () => {
    clients.openWindow(
      "https://example.blog.com/2015/03/04/something-new.html",
    );
  });
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushEvent#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushEvent`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushEvent#browser_compatibility>_

## See also

- [Push API](/en-US/docs/Web/API/Push_API)
- [Service Worker API](/en-US/docs/Web/API/Service_Worker_API)
