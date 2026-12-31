---
title: Access-Control-Request-Headers header
short-title: Access-Control-Request-Headers
slug: Web/HTTP/Reference/Headers/Access-Control-Request-Headers
page-type: http-header
browser-compat: http.headers.Access-Control-Request-Headers
sidebar: http
---

The HTTP **`Access-Control-Request-Headers`** request header is used by browsers when issuing a preflight request to let the server know which [HTTP headers](/en-US/docs/Web/HTTP/Reference/Headers) the client might send when the actual request is made (such as with `fetch()` or `XMLHttpRequest.setRequestHeader()`). The complementary server-side header of `Access-Control-Allow-Headers` will answer this browser-side header.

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
Access-Control-Request-Headers: <header-name>,<header-name>,…
```

## Directives

- `<header-name>`
  - : A sorted list of unique, comma-separated, lowercase [HTTP headers](/en-US/docs/Web/HTTP/Reference/Headers) that are included in the request.

## Examples

```http
Access-Control-Request-Headers: content-type,x-pingother
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Access-Control-Request-Headers`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Access-Control-Request-Headers`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Request-Headers#browser_compatibility>_

## See also

- `Access-Control-Request-Method`
