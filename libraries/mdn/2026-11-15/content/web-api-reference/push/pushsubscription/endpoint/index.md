---
title: "PushSubscription: endpoint property"
short-title: endpoint
slug: Web/API/PushSubscription/endpoint
page-type: web-api-instance-property
browser-compat: api.PushSubscription.endpoint
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`endpoint`** read-only property of the
`PushSubscription` interface returns a string containing
the endpoint associated with the push subscription.

The endpoint takes the form of a custom URL pointing to a push server, which can be
used to send a push message to the particular service worker instance that subscribed to
the push service. For this reason, it is a good idea to keep your endpoint a secret, so
others do not hijack it and abuse the push functionality.

## Value

A string.

## Examples

```js
navigator.serviceWorker.ready.then((reg) => {
  reg.pushManager.subscribe({ userVisibleOnly: true }).then((subscription) => {
    console.log(subscription.endpoint);

    // At this point you would most likely send the subscription
    // endpoint to your server, save it, then use it to send a
    // push message at a later date
  });
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushSubscription.endpoint`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/endpoint#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushSubscription.endpoint`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/endpoint#browser_compatibility>_
