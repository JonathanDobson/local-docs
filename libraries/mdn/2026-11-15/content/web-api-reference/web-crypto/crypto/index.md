---
title: Crypto
slug: Web/API/Crypto
page-type: web-api-interface
browser-compat: api.Crypto
---

> **Note:** This feature is available in Web Workers.

The **`Crypto`** interface represents basic cryptography features available in the current context.
It allows access to a cryptographically strong random number generator and to cryptographic primitives.

The `Crypto` is available in windows using the `Window.crypto` property and in workers using the `WorkerGlobalScope.crypto` property.

## Instance properties

- `Crypto.subtle` _(read-only)_ _(secure context)_
  - : Returns a `SubtleCrypto` object providing access to common cryptographic primitives, like hashing, signing, encryption, or decryption.

## Instance methods

- `Crypto.getRandomValues()`
  - : Fills the passed `TypedArray` with cryptographically sound random values.
- `Crypto.randomUUID()` _(secure context)_
  - : Returns a randomly generated, 36 character long v4 UUID.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Crypto`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Crypto#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Crypto`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Crypto#browser_compatibility>_

## See also

- [Web security](/en-US/docs/Web/Security)
- [Secure contexts](/en-US/docs/Web/Security/Defenses/Secure_Contexts)
- [Features restricted to secure contexts](/en-US/docs/Web/Security/Defenses/Secure_Contexts/features_restricted_to_secure_contexts)
- [Transport Layer Security](/en-US/docs/Web/Security/Defenses/Transport_Layer_Security)
- [Strict-Transport-Security](/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security)
