---
title: "CryptoKey: algorithm property"
short-title: algorithm
slug: Web/API/CryptoKey/algorithm
page-type: web-api-instance-property
browser-compat: api.CryptoKey.algorithm
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The read-only **`algorithm`** property of the `CryptoKey` interface returns an object describing the algorithm for which this key can be used, and any associated extra parameters.

The object returned depends on the algorithm used to generate the key.

## Value

An object matching:

- [`AesKeyGenParams`](/en-US/docs/Web/API/AesKeyGenParams) if the algorithm is any of the AES variants.
- [`RsaHashedKeyGenParams`](/en-US/docs/Web/API/RsaHashedKeyGenParams) if the algorithm is any of the RSA variants.
- [`EcKeyGenParams`](/en-US/docs/Web/API/EcKeyGenParams) if the algorithm is any of the EC variants.
- [`HmacKeyGenParams`](/en-US/docs/Web/API/HmacKeyGenParams) if the algorithm is HMAC.

For `RsaHashedKeyGenParams` and `HmacKeyGenParams`, the `hash` property is always in the object form (with a property called `name`), not the string form.

## Examples

```js
const rawKey = window.crypto.getRandomValues(new Uint8Array(16));

// Import an AES secret key from an ArrayBuffer containing the raw bytes.
// Takes an ArrayBuffer string containing the bytes, and returns a Promise
// that will resolve to a CryptoKey representing the secret key.
function importSecretKey(rawKey) {
  return window.crypto.subtle.importKey("raw", rawKey, "AES-GCM", true, [
    "encrypt",
    "decrypt",
  ]);
}

importSecretKey(rawKey).then((key) =>
  console.log(
    `This key is to be used with the ${key.algorithm.name} algorithm.`,
  ),
);
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.CryptoKey.algorithm`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/algorithm#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.CryptoKey.algorithm`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/algorithm#browser_compatibility>_
