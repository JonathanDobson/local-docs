---
title: X-Forwarded-Host header
short-title: X-Forwarded-Host
slug: Web/HTTP/Reference/Headers/X-Forwarded-Host
page-type: http-header
status:
  - non-standard
sidebar: http
---

The HTTP **`X-Forwarded-Host`** (XFH) request header is a de-facto standard header for identifying the original host requested by the client in the `Host` HTTP request header.

Host names and ports of reverse proxies (load balancers, CDNs) may differ from the origin server handling the request, in that case the `X-Forwarded-Host` header is useful to determine which `Host` was originally used.

A standardized version of this header is the HTTP `Forwarded` header, although it's much less frequently used.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>Request header</td>
    </tr>
    <tr>
      <th scope="row">Forbidden request header</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
X-Forwarded-Host: <host>
```

## Directives

- `<host>`
  - : The domain name of the forwarded server.

## Examples

```http
X-Forwarded-Host: id42.example-cdn.com
```

## Specifications

Not part of any current specification.

## See also

- `X-Forwarded-For`, `X-Forwarded-Proto` headers
- `Host`
- `Forwarded`
