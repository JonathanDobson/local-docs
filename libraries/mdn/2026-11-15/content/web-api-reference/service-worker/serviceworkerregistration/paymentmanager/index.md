---
title: "ServiceWorkerRegistration: paymentManager property"
short-title: paymentManager
slug: Web/API/ServiceWorkerRegistration/paymentManager
page-type: web-api-instance-property
status:
  - experimental
browser-compat: api.ServiceWorkerRegistration.paymentManager
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`paymentManager`** read-only property of the
`ServiceWorkerRegistration` interface returns a payment app's `PaymentManager` instance, which is used to manage various payment app functionality.

## Value

A `PaymentManager` object instance.

## Examples

```js
navigator.serviceWorker.register("serviceworker.js").then((registration) => {
  registration.paymentManager.userHint = "Card number should be 16 digits";

  registration.paymentManager
    .enableDelegations(["shippingAddress", "payerName"])
    .then(() => {
      // …
    });

  // …
});
```

- `PaymentManager.userHint` is used to provide a hint for the browser to display along with the payment app's name and icon in the Web-based Payment Handler UI.
- `PaymentManager.enableDelegations()` is used to delegate responsibility for providing various parts of the required payment information to the payment app rather than collecting it from within the merchant website.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.paymentManager`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/paymentManager#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.ServiceWorkerRegistration.paymentManager`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/paymentManager#browser_compatibility>_

## See also

- Web-based Payment Handler API
- [Web-based payment apps overview](https://web.dev/articles/web-based-payment-apps-overview)
- [Setting up a payment method](https://web.dev/articles/setting-up-a-payment-method)
- [Life of a payment transaction](https://web.dev/articles/life-of-a-payment-transaction)
- [Using the Payment Request API](/en-US/docs/Web/API/Payment_Request_API/Using_the_Payment_Request_API)
- [Payment processing concepts](/en-US/docs/Web/API/Payment_Request_API/Concepts)
