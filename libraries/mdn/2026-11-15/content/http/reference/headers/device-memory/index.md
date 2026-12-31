---
title: Device-Memory header
short-title: Device-Memory
slug: Web/HTTP/Reference/Headers/Device-Memory
page-type: http-header
status:
  - deprecated
  - non-standard
browser-compat: http.headers.Device-Memory
sidebar: http
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Non-standard:** this feature is not on a standards track.

> [!WARNING]
> The `Device-Memory` header was standardized as `Sec-CH-Device-Memory` and the new name is now preferred.

The HTTP **`Device-Memory`** request header is used in [device client hints](/en-US/docs/Web/HTTP/Guides/Client_hints#device_client_hints) to indicate the approximate amount of available RAM on the client device, in gigabytes.
The header is part of the Device Memory API.

Client hints are accessible only on secure origins.
A server has to opt in to receive the `Device-Memory` header from the client, by first sending the `Accept-CH` response header.
Servers that opt in to the `Device-Memory` client hint will typically also specify it in the `Vary` header to inform caches that the server may send different responses based on the header value in a request.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>
        Request header,
        <a href="/en-US/docs/Web/HTTP/Guides/Client_hints">Client hint</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Forbidden request header</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Device-Memory: <number>
```

## Directives

- `<number>`
  - : The approximate amount of device RAM.

    The amount of device RAM can be used as a fingerprinting variable, so values for the header are intentionally coarse to reduce the potential for its misuse.
    Values are only reported in powers of two, and are clamped to an implementation-defined minimum lower value and a maximum upper value.
    These bounds may change over time (see [browser compatibility table](#browser_compatibility)).

    For example, if a browser does not report below `2` or above `32` then the value is one of: `2`, `4`, `8`, `16`, `32`.

## Examples

The server first needs to opt in to receive `Device-Memory` header by sending the `Accept-CH` response header containing `Device-Memory`:

```http
Accept-CH: Device-Memory
```

Then on subsequent requests the client might send `Device-Memory` header back:

```http
Device-Memory: 1
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Device-Memory`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Device-Memory#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Device-Memory`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Device-Memory#browser_compatibility>_

## See also

- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
- Device Memory API
- `Navigator.deviceMemory`
- `WorkerNavigator.deviceMemory`
- Device and responsive image client hints
  - `Sec-CH-Device-Memory`
  - `Sec-CH-DPR`
  - `Sec-CH-Viewport-Height`
  - `Sec-CH-Viewport-Width`
  - `Sec-CH-Width`
  - `DPR` _(deprecated)_
  - `Content-DPR` _(deprecated)_
  - `Viewport-Width` _(deprecated)_
  - `Width` _(deprecated)_
- `Accept-CH`
- [HTTP Caching: Vary](/en-US/docs/Web/HTTP/Guides/Caching#vary) and `Vary`
