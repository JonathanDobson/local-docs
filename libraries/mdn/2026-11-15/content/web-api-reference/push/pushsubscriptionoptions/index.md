---
title: PushSubscriptionOptions
slug: Web/API/PushSubscriptionOptions
page-type: web-api-interface
browser-compat: api.PushSubscriptionOptions
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`PushSubscriptionOptions`** interface of the `Push API` represents the options associated with a push subscription.

The read-only `PushSubscriptionOptions` object is returned by calling `PushSubscription.options` on a `PushSubscription`. This interface has no constructor of its own.

## Instance properties

- `PushSubscriptionOptions.userVisibleOnly` _(read-only)_
  - : A boolean value indicating that the returned push
    subscription will only be used for messages whose effect is made visible to the user.
- `PushSubscriptionOptions.applicationServerKey` _(read-only)_
  - : A public key your push server will use to send
    messages to client apps via a push server.

## Examples

Calling `PushSubscription.options` on a `PushSubscription` returns a `PushSubscriptionOptions` object. In the example below this is printed to the console.

```js
navigator.serviceWorker.ready.then((reg) => {
  reg.pushManager.getSubscription().then((subscription) => {
    const options = subscription.options;
    console.log(options); // a PushSubscriptionOptions object
  });
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushSubscriptionOptions`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushSubscriptionOptions#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushSubscriptionOptions`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushSubscriptionOptions#browser_compatibility>_
