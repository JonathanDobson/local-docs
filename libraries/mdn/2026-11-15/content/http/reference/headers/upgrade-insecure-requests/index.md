---
title: Upgrade-Insecure-Requests header
short-title: Upgrade-Insecure-Requests
slug: Web/HTTP/Reference/Headers/Upgrade-Insecure-Requests
page-type: http-header
browser-compat: http.headers.Upgrade-Insecure-Requests
sidebar: http
---

The HTTP **`Upgrade-Insecure-Requests`** request header sends a signal to the server indicating the client's preference for an encrypted and authenticated response, and that the client can successfully handle the `upgrade-insecure-requests` [CSP](/en-US/docs/Web/HTTP/Guides/CSP) directive.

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
Upgrade-Insecure-Requests: <boolean>
```

## Directives

- `<boolean>`
  - : `1` indicates 'true' and is the only valid value for this field.

## Examples

### Using Upgrade-Insecure-Requests

A client's request signals to the server that it supports the upgrade mechanisms of `upgrade-insecure-requests`:

```http
GET / HTTP/1.1
Host: example.com
Upgrade-Insecure-Requests: 1
```

The server can now redirect to a secure version of the site. A `Vary` header can be used so that the site isn't served by caches to clients that don't support the upgrade mechanism.

```http
Location: https://example.com/
Vary: Upgrade-Insecure-Requests
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Upgrade-Insecure-Requests`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade-Insecure-Requests#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Upgrade-Insecure-Requests`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Upgrade-Insecure-Requests#browser_compatibility>_

## See also

- `Content-Security-Policy`
- CSP `upgrade-insecure-requests` directive
- [HTTP Caching: Vary](/en-US/docs/Web/HTTP/Guides/Caching#vary) and `Vary` header
