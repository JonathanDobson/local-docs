---
title: Access-Control-Request-Method header
short-title: Access-Control-Request-Method
slug: Web/HTTP/Reference/Headers/Access-Control-Request-Method
page-type: http-header
browser-compat: http.headers.Access-Control-Request-Method
sidebar: http
---

The HTTP **`Access-Control-Request-Method`** request header is used by browsers when issuing a preflight request to let the server know which [HTTP method](/en-US/docs/Web/HTTP/Reference/Methods) will be used when the actual request is made.
This header is necessary because the preflight request is always an `OPTIONS` and doesn't use the same method as the actual request.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>Request header</td>
    </tr>
    <tr>
      <th scope="row">Forbidden request header</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Access-Control-Request-Method: <method>
```

## Directives

- `<method>`
  - : An [HTTP request method](/en-US/docs/Web/HTTP/Reference/Methods); for example, `GET`, `POST`, or `DELETE`.

## Examples

```http
Access-Control-Request-Method: POST
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Access-Control-Request-Method`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Method#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Access-Control-Request-Method`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Method#browser_compatibility>_

## See also

- `Access-Control-Request-Headers`
