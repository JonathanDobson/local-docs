---
title: "SubtleCrypto: decrypt() method"
short-title: decrypt()
slug: Web/API/SubtleCrypto/decrypt
page-type: web-api-instance-method
browser-compat: api.SubtleCrypto.decrypt
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Note:** This feature is available in Web Workers.

The **`decrypt()`** method of the `SubtleCrypto` interface decrypts some encrypted data.
It takes as arguments a key to decrypt with, some optional extra parameters, and the data to decrypt (also known as "ciphertext").
It returns a `Promise` which will be fulfilled with the decrypted data (also known as "plaintext").

## Syntax

```js-nolint
decrypt(algorithm, key, data)
```

### Parameters

- `algorithm`
  - : An object specifying the [algorithm](#supported_algorithms) to be used, and any extra parameters as required.
    The values given for the extra parameters must match those passed into the corresponding `encrypt()` call.
    - To use [RSA-OAEP](#rsa-oaep), pass an `RsaOaepParams` object.
    - To use [AES-CTR](#aes-ctr), pass an `AesCtrParams` object.
    - To use [AES-CBC](#aes-cbc), pass an `AesCbcParams` object.
    - To use [AES-GCM](#aes-gcm), pass an `AesGcmParams` object.

- `key`
  - : A `CryptoKey` containing the key to be used for decryption.
    If using RSA-OAEP, this is the `privateKey` property of the `CryptoKeyPair` object.
- `data`
  - : An `ArrayBuffer`, a `TypedArray`, or a `DataView` containing the data to be decrypted (also known as ciphertext).

### Return value

A `Promise` that fulfills with an `ArrayBuffer` containing the plaintext.

### Exceptions

The promise is rejected when the following exceptions are encountered:

- `InvalidAccessError` `DOMException`
  - : Raised when the requested operation is not valid for the provided key (e.g., invalid encryption algorithm, or invalid key for the specified encryption algorithm).
- `OperationError` `DOMException`
  - : Raised when the operation failed for an operation-specific reason (e.g., algorithm parameters of invalid sizes, or there was an error decrypting the ciphertext).

## Supported algorithms

The `decrypt()` method supports the same algorithms as the [`encrypt()`](/en-US/docs/Web/API/SubtleCrypto/encrypt#supported_algorithms) method.

## Examples

> [!NOTE]
> You can [try the working examples](https://mdn.github.io/dom-examples/web-crypto/encrypt-decrypt/index.html) on GitHub.

### RSA-OAEP

This code decrypts `ciphertext` using RSA-OAEP. [See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/rsa-oaep.js)

```js
function decryptMessage(privateKey, ciphertext) {
  return window.crypto.subtle.decrypt(
    { name: "RSA-OAEP" },
    privateKey,
    ciphertext,
  );
}
```

### AES-CTR

This code decrypts `ciphertext` using AES in CTR mode.
Note that `counter` must match the value that was used for encryption. [See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/aes-ctr.js)

```js
function decryptMessage(key, ciphertext) {
  return window.crypto.subtle.decrypt(
    { name: "AES-CTR", counter, length: 64 },
    key,
    ciphertext,
  );
}
```

### AES-CBC

This code decrypts `ciphertext` using AES in CBC mode. Note that
`iv` must match the value that was used for encryption. [See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/aes-cbc.js)

```js
function decryptMessage(key, ciphertext) {
  // The iv value is the same as that used for encryption
  return window.crypto.subtle.decrypt({ name: "AES-CBC", iv }, key, ciphertext);
}
```

### AES-GCM

This code decrypts `ciphertext` using AES in GCM mode. Note that
`iv` must match the value that was used for encryption. [See the complete code on GitHub.](https://github.com/mdn/dom-examples/blob/main/web-crypto/encrypt-decrypt/aes-gcm.js)

```js
function decryptMessage(key, ciphertext) {
  // The iv value is the same as that used for encryption
  return window.crypto.subtle.decrypt({ name: "AES-GCM", iv }, key, ciphertext);
}
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.SubtleCrypto.decrypt`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/decrypt#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.SubtleCrypto.decrypt`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/decrypt#browser_compatibility>_

## See also

- `SubtleCrypto.encrypt()`.
- [RFC 3447](https://datatracker.ietf.org/doc/html/rfc3447) specifies RSAOAEP.
- [NIST SP800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final) specifies CTR mode.
- [NIST SP800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final) specifies CBC mode.
- [NIST SP800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final) specifies GCM mode.
- [FIPS 198-1](https://csrc.nist.gov/files/pubs/fips/198-1/final/docs/fips-198-1_final.pdf) specifies HMAC.
