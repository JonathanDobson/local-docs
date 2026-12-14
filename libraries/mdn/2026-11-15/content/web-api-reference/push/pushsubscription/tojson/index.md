---
title: "PushSubscription: toJSON() method"
short-title: toJSON()
slug: Web/API/PushSubscription/toJSON
page-type: web-api-instance-method
browser-compat: api.PushSubscription.toJSON
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`toJSON()`** method of the `PushSubscription` interface returns a JSON-serializable plain object representing the `PushSubscription` object.

The method is automatically called by `JSON.stringify()` when a `PushSubscription` object is encountered during [JSON](/en-US/docs/Glossary/JSON) serialization.

## Syntax

```js-nolint
toJSON()
```

### Parameters

None.

### Return value

A JSON-serializable plain object containing the following properties:

- `endpoint`
- `expirationTime`
- `keys`: the `p256dh` and `auth` values returned by `getKey()`, encoded as [base64url](/en-US/docs/Glossary/Base64) strings without padding

Unless stated otherwise, each property's value is copied as-is.

## Examples

### Calling toJSON() directly

This example obtains a `PushSubscription` object. Calling `toJSON()` directly returns a plain object. Its properties have the same values as the corresponding properties of the original object.

```js
navigator.serviceWorker.ready.then((reg) => {
  reg.pushManager.getSubscription().then((subscription) => {
    const json = subscription.toJSON();
    console.log(json); // A plain object
    console.log(typeof json); // "object"
    console.log(json.endpoint); // Same value as subscription.endpoint
  });
});
```

### Serializing to a JSON string

Within the `getSubscription()` callback from the previous example, the same object can be serialized using `JSON.stringify()`, which calls the `toJSON()` method automatically.

```js
console.log(JSON.stringify(subscription));
```

This would log a JSON string like so (formatted for readability):

```json
{
  "endpoint": "https://push.example.com/subscriptions/12345",
  "expirationTime": null,
  "keys": {
    "p256dh": "...",
    "auth": "..."
  }
}
```

The base64url-encoded key values are abbreviated as `"..."` for readability.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.PushSubscription.toJSON`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/toJSON#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.PushSubscription.toJSON`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/toJSON#browser_compatibility>_
