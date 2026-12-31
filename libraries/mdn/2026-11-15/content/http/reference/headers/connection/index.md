---
title: Connection header
short-title: Connection
slug: Web/HTTP/Reference/Headers/Connection
page-type: http-header
browser-compat: http.headers.Connection
sidebar: http
---

The HTTP **`Connection`** header controls whether the network connection stays open after the current transaction finishes.
If the value sent is `keep-alive`, the connection is persistent and not closed, allowing subsequent requests to the same server on the same connection.

> [!WARNING]
> Connection-specific header fields such as `Connection` and `Keep-Alive` are prohibited in [HTTP/2](https://httpwg.org/specs/rfc9113.html#ConnectionSpecific) and [HTTP/3](https://httpwg.org/specs/rfc9114.html#header-formatting).
> Chrome and Firefox ignore them in HTTP/2 responses, but Safari conforms to the HTTP/2 spec requirements and does not load any response that contains them.

All hop-by-hop headers, including the standard [hop-by-hop](/en-US/docs/Web/HTTP/Reference/Headers#hop-by-hop_headers) headers (`Keep-Alive`, `Transfer-Encoding`, `TE`, `Connection`, `Trailer`, `Upgrade`, `Proxy-Authorization`, and `Proxy-Authenticate`) must be listed in the `Connection` header, so that the first proxy knows it has to consume them and not forward them further.

The default value of `Connection` changed between HTTP/1.0 and HTTP/1.1.
Therefore, to ensure backwards compatibility, browsers often send `Connection: keep-alive` explicitly, even though it's the default in HTTP/1.1.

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
Connection: keep-alive
Connection: close
```

## Directives

- `close`
  - : Indicates that either the client or the server would like to close the connection.
    This is the default on HTTP/1.0 requests.
- any comma-separated list of HTTP headers (usually `keep-alive` only)
  - : Indicates that the client would like to keep the connection open. Keeping a connection open is the default on HTTP/1.1 requests.
    The list of headers are the name of the header to be removed by the first non-transparent proxy or cache in-between: these headers define the connection between the emitter and the first entity, not the destination node.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Connection`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Connection#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Connection`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Connection#browser_compatibility>_

## See also

- [Connection management in HTTP/1.x](/en-US/docs/Web/HTTP/Guides/Connection_management_in_HTTP_1.x)
- [Protocol upgrade mechanism](/en-US/docs/Web/HTTP/Guides/Protocol_upgrade_mechanism)
