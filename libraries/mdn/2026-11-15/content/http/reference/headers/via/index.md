---
title: Via header
short-title: Via
slug: Web/HTTP/Reference/Headers/Via
page-type: http-header
browser-compat: http.headers.Via
sidebar: http
---

The **`Via`** request and response header is added by proxies, both forward and reverse.
It is used for tracking message forwards, avoiding request loops, and identifying the protocol capabilities of senders along the request/response chain.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>
        Request header,
        Response header
      </td>
    </tr>
    <tr>
      <th scope="row">Forbidden request header</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Via: [<protocol-name>/]<protocol-version> <host>[:<port>]
Via: [<protocol-name>/]<protocol-version> <pseudonym>
```

## Directives

- `<protocol-name>` _(optional)_
  - : The name of the protocol used, such as "HTTP".
- `<protocol-version>`
  - : The version of the protocol used, such as "1.1".
- `<host>`
  - : Public proxy URL and optional `<port>`.
    If a host is not provided, then a `<pseudonym>` must be used.
- `<pseudonym>`
  - : Name/alias of an internal proxy.
    If a pseudonym is not provided, then a `<host>` must be used.

## Examples

```http
Via: 1.1 vegur
Via: HTTP/1.1 GWA
Via: 1.0 fred, 1.1 p.example.net
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Via`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Via#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Via`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Via#browser_compatibility>_

## See also

- `X-Forwarded-For`
- [Heroku's proxy library Vegur](https://github.com/heroku/vegur)
