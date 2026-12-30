---
title: Viewport-Width header
short-title: Viewport-Width
slug: Web/HTTP/Reference/Headers/Viewport-Width
page-type: http-header
status:
  - deprecated
  - non-standard
browser-compat: http.headers.Viewport-Width
sidebar: http
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Non-standard:** this feature is not on a standards track.

> [!WARNING]
> The `Viewport-Width` header was standardized as `Sec-CH-Viewport-Width` and the new name is now preferred.

The HTTP **`Viewport-Width`** request header is a [device client hint](/en-US/docs/Web/HTTP/Guides/Client_hints) which provides the client's layout viewport width in CSS pixels.
The value is rounded up to the smallest following integer (i.e., ceiling value).

The hint can be used with other screen-specific hints to deliver images optimized for a specific screen size, or to omit resources that are not needed for a particular screen width.
If the `Viewport-Width` header appears more than once in a message the last occurrence is used.

A server has to opt-in to receive the `Viewport-Width` header from the client, by sending the `Accept-CH` response header.
Servers that opt-in will typically also specify it in the `Vary` header which informs caches that the server may send different responses based on the header value in a request.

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
Viewport-Width: <number>
```

## Directives

- `<number>`
  - : The width of the user's viewport in CSS pixels, rounded up to the nearest integer.

## Examples

### Using Viewport-Width

A server must first opt-in to receive the `Viewport-Width` header by sending the response header `Accept-CH` containing the directive `Viewport-Width`.

```http
Accept-CH: Viewport-Width
```

In subsequent requests, the client might send `Viewport-Width` header:

```http
Viewport-Width: 320
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Viewport-Width`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Viewport-Width#browser_compatibility>_

## See also

- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
- Device and responsive image client hints
  - `Sec-CH-Viewport-Width`
  - `Sec-CH-Viewport-Height`
  - `Sec-CH-Device-Memory`
  - `Sec-CH-DPR`
  - `Sec-CH-Width`
  - `DPR` _(deprecated)_
  - `Content-DPR` _(deprecated)_
  - `Device-Memory` _(deprecated)_
  - `Width` _(deprecated)_
- `Accept-CH`
- [HTTP Caching: Vary](/en-US/docs/Web/HTTP/Guides/Caching#vary) and `Vary` header
