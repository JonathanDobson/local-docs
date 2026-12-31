---
title: Trailer header
short-title: Trailer
slug: Web/HTTP/Reference/Headers/Trailer
page-type: http-header
browser-compat: http.headers.Trailer
sidebar: http
---

The HTTP **Trailer** request and response header allows the sender to include additional fields at the end of chunked messages in order to supply metadata that might be dynamically generated while the message body is sent.

> [!NOTE]
> The `TE` request header needs to be set to `trailers` to allow trailer fields.

> [!WARNING]
> Developers cannot access HTTP trailers via the Fetch API or XHR.
> Additionally, browsers ignore HTTP trailers, with the exception of `Server-Timing`.
> See [Browser compatibility](#browser_compatibility) for more information.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>
        Request header,
        Response header,
        Content header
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
Trailer: header-names
```

## Directives

- `header-names`
  - : HTTP header fields which will be present in the trailer part of chunked messages.
    The following header names are **disallowed**:
    - `Content-Encoding`, `Content-Type`, `Content-Range`, and `Trailer`
    - Authentication headers (e.g., `Authorization` or `Set-Cookie`)
    - Message framing headers (e.g., `Transfer-Encoding` and `Content-Length`)
    - Routing headers (e.g., `Host`)
    - Request modifiers (e.g., controls and conditionals, like `Cache-Control`, `Max-Forwards`, or `TE`)

## Examples

### Server-Timing as HTTP trailer

Some browsers support showing server timing data in developer tools when the `Server-Timing` header is sent as a trailer.
In the following response, the `Trailer` header is used to indicate that a `Server-Timing` header will follow the response body.
A metric `custom-metric` with a duration of `123.4` milliseconds is sent:

```http
HTTP/1.1 200 OK
Transfer-Encoding: chunked
Trailer: Server-Timing

--- response body ---
Server-Timing: custom-metric;dur=123.4
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Trailer`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Trailer#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Trailer`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Trailer#browser_compatibility>_

## See also

- `Server-Timing`
- `Transfer-Encoding`
- `TE`
- [Chunked transfer encoding](https://en.wikipedia.org/wiki/Chunked_transfer_encoding)
