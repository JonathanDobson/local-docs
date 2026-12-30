---
title: "CryptoKey: type property"
short-title: type
slug: Web/API/CryptoKey/type
page-type: web-api-instance-property
browser-compat: api.CryptoKey.type
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The read-only **`type`** property of the `CryptoKey` interface indicates which kind of key is represented by the object. It can have the following values:

- `"secret"`: This key is a secret key for use with a symmetric algorithm.
- `"private"`: This key is the private half of an asymmetric algorithm's [`CryptoKeyPair`](/en-US/docs/Web/API/CryptoKeyPair).
- `"public"`: This key is the public half of an asymmetric algorithm's [`CryptoKeyPair`](/en-US/docs/Web/API/CryptoKeyPair).

## Value

One of the following strings: `"secret"`, `"private"`, or `"public"`.

## Examples

This function verifies a message using `SubtleCrypto.verify()` and a public key given in the parameter. If the key is not a public key, it always returns `"invalid"`, as such verification is fundamentally insecure.

```js
async function verifyMessage(publicKey) {
  const signatureValue = document.querySelector(
    ".rsassa-pkcs1 .signature-value",
  );
  signatureValue.classList.remove("valid", "invalid");

  let result = false; // By default, it is invalid

  if (publicKey.type === "public") {
    const encoded = getMessageEncoding();
    result = await window.crypto.subtle.verify(
      "RSASSA-PKCS1-v1_5",
      publicKey,
      signature,
      encoded,
    );
  }

  signatureValue.classList.add(result ? "valid" : "invalid");
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.CryptoKey.type`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/type#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.CryptoKey.type`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/type#browser_compatibility>_
