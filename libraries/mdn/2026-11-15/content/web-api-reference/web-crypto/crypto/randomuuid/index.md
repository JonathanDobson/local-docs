---
title: "Crypto: randomUUID() method"
short-title: randomUUID()
slug: Web/API/Crypto/randomUUID
page-type: web-api-instance-method
browser-compat: api.Crypto.randomUUID
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`randomUUID()`** method of the `Crypto` interface is used to generate a v4 UUID using a cryptographically secure random number generator.

## Syntax

```js-nolint
randomUUID()
```

### Parameters

None.

### Return value

A string containing a randomly generated, 36 character long v4 UUID.

## Examples

```js
/* Assuming that self.crypto.randomUUID() is available */

let uuid = self.crypto.randomUUID();
console.log(uuid); // for example "36b8f84d-df4e-4d49-b662-bcde71a8764f"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Crypto.randomUUID`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Crypto/randomUUID#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Crypto.randomUUID`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Crypto/randomUUID#browser_compatibility>_

## See also

- [Web Crypto API](/en-US/docs/Web/API/Web_Crypto_API)
- `Crypto.getRandomValues`, a source for arbitrary amounts of secure random bytes.
