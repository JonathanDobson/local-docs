---
title: "PushSubscription: unsubscribe() method"
short-title: unsubscribe()
slug: Web/API/PushSubscription/unsubscribe
page-type: web-api-instance-method
browser-compat: api.PushSubscription.unsubscribe
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The `unsubscribe()` method of the `PushSubscription` interface
returns a `Promise` that resolves to a boolean value when the
current subscription is successfully unsubscribed.

## Syntax

```js-nolint
unsubscribe()
```

### Parameters

None.

### Return value

A `Promise` that resolves to a boolean value when the current
subscription is successfully unsubscribed.

## Examples

```js
navigator.serviceWorker.ready.then((reg) => {
  reg.pushManager.getSubscription().then((subscription) => {
    subscription
      .unsubscribe()
      .then((successful) => {
        // You've successfully unsubscribed
      })
      .catch((e) => {
        // Unsubscribing failed
      });
  });
});
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushSubscription.unsubscribe`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/unsubscribe#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushSubscription.unsubscribe`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/unsubscribe#browser_compatibility>_

## See also

- `PushManager.getSubscription`
