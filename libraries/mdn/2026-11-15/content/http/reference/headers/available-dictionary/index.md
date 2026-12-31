---
title: Available-Dictionary header
short-title: Available-Dictionary
slug: Web/HTTP/Reference/Headers/Available-Dictionary
page-type: http-header
status:
  - experimental
browser-compat: http.headers.Available-Dictionary
sidebar: http
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The HTTP **`Available-Dictionary`** request header allows the browser to specify the best matching dictionary it has to allow the server to use Compression Dictionary Transport for a resource request.

Clients can send an `Available-Dictionary` header when they support `dcb` or `dcz` encodings. The header is a colon-surrounded base-64 encoded SHA-256 hash of the dictionary contents.

See the [Compression Dictionary Transport guide](/en-US/docs/Web/HTTP/Guides/Compression_dictionary_transport) for more information.

## Syntax

```http
Available-Dictionary: :<base64-hash>:
```

## Directives

- `<base64-hash>`
  - : A base-64 encoded SHA-256 hash of the dictionary contents.

## Examples

```http
Accept-Encoding: gzip, br, zstd, dcb, dcz
Available-Dictionary: :pZGm1Av0IEBKARczz7exkNYsZb8LzaMrV7J32a2fFG4=:
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Available-Dictionary`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Available-Dictionary#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Available-Dictionary`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Available-Dictionary#browser_compatibility>_

## See also

- [Compression Dictionary Transport guide](/en-US/docs/Web/HTTP/Guides/Compression_dictionary_transport)
- `Use-As-Dictionary`
- `Dictionary-ID`
