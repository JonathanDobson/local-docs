---
title: DPR header
short-title: DPR
slug: Web/HTTP/Reference/Headers/DPR
page-type: http-header
status:
  - deprecated
  - non-standard
browser-compat: http.headers.DPR
sidebar: http
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Non-standard:** this feature is not on a standards track.

> [!WARNING]
> The `DPR` header was standardized as `Sec-CH-DPR` and the new name is now preferred.

The HTTP **`DPR`** request header provides [device client hints](/en-US/docs/Web/HTTP/Guides/Client_hints) about the client device pixel ratio (DPR).
This ratio is the number of physical device pixels corresponding to every CSS pixel.

The hint is useful when selecting image sources that best correspond to a screen's pixel density.
This is similar to the role played by `x` descriptors in the `<img>` [`srcset`](/en-US/docs/Web/HTML/Reference/Elements/img#srcset) attribute to allow user agents to select a preferred image.

If a server uses the `DPR` hint to choose which resource is sent in a response, the response must include the `Content-DPR` header.
The client must use the value in `Content-DPR` for layout if it differs from the value in the request's `DPR` header.

If the `DPR` header appears more than once in a message the last occurrence is used.

Servers that opt in to the `DPR` client hint will typically also specify it in the `Vary` header to inform caches that the server may send different responses based on the header value in a request.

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
DPR: <number>
```

## Directives

- `<number>`
  - : The client device pixel ratio.

## Examples

A server must first opt in to receive the `DPR` header by sending the response header `Accept-CH` containing the directive `DPR`.

```http
Accept-CH: DPR
```

Then on subsequent requests the client might send `DPR` header to the server:

```http
DPR: 2.0
```

If a request with the `DPR` header (as shown above) is for an image resource, then the server response must include the `Content-DPR` header:

```http
Content-DPR: 2.0
```

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.DPR`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/DPR#browser_compatibility>_

## See also

- Device and responsive image client hints
  - `Sec-CH-DPR`
  - `Sec-CH-Device-Memory`
  - `Sec-CH-Viewport-Height`
  - `Sec-CH-Viewport-Width`
  - `Sec-CH-Width`
  - `Content-DPR` _(deprecated)_
  - `Device-Memory` _(deprecated)_
  - `Viewport-Width` _(deprecated)_
  - `Width` _(deprecated)_
- `Accept-CH`
- [HTTP Caching: Vary](/en-US/docs/Web/HTTP/Guides/Caching#vary) and `Vary`
- [Improving user privacy and developer experience with User-Agent Client Hints](https://developer.chrome.com/docs/privacy-security/user-agent-client-hints) (developer.chrome.com)
