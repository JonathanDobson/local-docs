---
title: Location header
short-title: Location
slug: Web/HTTP/Reference/Headers/Location
page-type: http-header
browser-compat: http.headers.Location
sidebar: http
---

The HTTP **`Location`** response header indicates the URL to redirect a page to.
It only provides a meaning when served with a `3XX` [redirection response](/en-US/docs/Web/HTTP/Reference/Status#redirection_messages) or a `201 Created` status response.

In redirections, the HTTP method used to make the redirected request to fetch the page pointed to by `Location` depends on the original method and the kind of redirection:

- `303 See Other` responses always result in a `GET` request in the redirection.
- `307 Temporary Redirect` and `308 Permanent Redirect` use the same method as the initiating request.
- `301 Moved Permanently` and `302 Found` should use the same request method as the initiating request, although this is not guaranteed for older user-agents.

All responses with one of the above status codes include a `Location` header.

In cases of resource creation, it indicates the URL of the newly-created resource so that a client can make a request for it immediately.

`Location` and `Content-Location` are different.
`Content-Location` indicates the URL to use to directly access the resource in future when [content negotiation](/en-US/docs/Web/HTTP/Guides/Content_negotiation) occurred.
`Location` is associated with the response, while `Content-Location` is associated with the representation that was returned.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>Response header</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Location: <url>
```

## Directives

- `<url>`
  - : May be relative to the request URL or an absolute URL.

## Examples

```http
Location: /index.html
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Location`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Location#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Location`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Location#browser_compatibility>_

## See also

- `Content-Location`
- Status responses including a `Location` header: `201`, `301`, `302`, `303`, `307`, `308`.
