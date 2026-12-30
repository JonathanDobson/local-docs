---
title: From header
short-title: From
slug: Web/HTTP/Reference/Headers/From
page-type: http-header
browser-compat: http.headers.From
sidebar: http
---

The HTTP **`From`** request header contains an Internet email address for an administrator who controls an automated user agent.

If you are running a robotic user agent (a web crawler, for example), the `From` header must be sent in requests so you can be contacted if problems occur, such as a bot sending excessive, unwanted, or invalid requests.

> [!WARNING]
> You must not use the `From` header for access control or authentication.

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
From: <email>
```

## Directives

- `<email>`
  - : A machine-usable email address.

## Examples

```http
From: webmaster@example.org
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.From`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/From#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.From`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/From#browser_compatibility>_

## See also

- `Host`
