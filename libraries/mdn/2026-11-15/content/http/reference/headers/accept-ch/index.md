---
title: Accept-CH header
short-title: Accept-CH
slug: Web/HTTP/Reference/Headers/Accept-CH
page-type: http-header
browser-compat: http.headers.Accept-CH
sidebar: http
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

The HTTP **`Accept-CH`** response header may be set by a server to specify which [client hint](/en-US/docs/Web/HTTP/Guides/Client_hints) headers should be included by the client in subsequent requests.
To ensure client hints are sent reliably, the `Accept-CH` header should be persisted for all secure requests.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>Response header</td>
    </tr>
    <tr>
      <th scope="row">
        CORS-safelisted response header
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Accept-CH: <client-hints-headers>

// Client hint headers in a comma-separated list
Accept-CH: <ch-header-one>, <ch-header-two>
```

## Examples

### Client hint response headers

The following response headers indicate that the server accepts `Sec-CH-Viewport-Width` and `Sec-CH-Width` [device client hints](/en-US/docs/Web/HTTP/Guides/Client_hints#device_client_hints) in subsequent requests.
The `Vary` header indicates which values were used to [vary the response](/en-US/docs/Web/HTTP/Guides/Client_hints#caching_and_client_hints) based on the accepted client hints.

```http
Accept-CH: Sec-CH-Viewport-Width, Sec-CH-Width
Vary: Sec-CH-Viewport-Width, Sec-CH-Width
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Accept-CH`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Accept-CH`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-CH#browser_compatibility>_

## See also

- `Vary`
