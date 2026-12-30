---
title: Alt-Svc header
short-title: Alt-Svc
slug: Web/HTTP/Reference/Headers/Alt-Svc
page-type: http-header
browser-compat: http.headers.Alt-Svc
sidebar: http
---

The HTTP **`Alt-Svc`** response header lets a server indicate that another network location (the "alternative service") can be treated as authoritative for that origin when making future requests.

Doing so allows new protocol versions to be advertised without affecting in-flight requests and can also help servers manage traffic. Using an alternative service is not visible to the end user; it does not change the URL or the origin of the request and does not introduce additional round trips.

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
Alt-Svc: clear
Alt-Svc: <protocol-id>=<alt-authority>; ma=<max-age>
Alt-Svc: <protocol-id>=<alt-authority>; ma=<max-age>; persist=1
```

- `clear`
  - : All alternative services of the origin are invalidated.
- `<protocol-id>`
  - : The Application-Layer Protocol Negotiation (ALPN) protocol identifier. Examples include `h2` for HTTP/2 and `h3-25` for draft 25 of the HTTP/3 protocol.
- `<alt-authority>`
  - : A quoted string specifying the alternative authority, consisting of an optional host override, a colon, and a mandatory port number.
- `ma=<max-age>` _(optional)_
  - : The number of seconds for which the alternative service is considered fresh.
    If omitted, it defaults to 24 hours.
    Alternative service entries can be cached for up to `<max-age>` seconds, minus the age of the response (from the `Age` header).
    Once the cached entry expires, the client can no longer use this alternative service for new connections.
- `persist=1` _(optional)_
  - : Entries are not deleted by network configuration changes.
    Cached alternative service entries are usually cleared on such changes.

Multiple entries can be specified in a single `Alt-Svc` header using comma as separator.
In that case, early entries are considered more preferable.

## Example

```http
Alt-Svc: h2=":443"; ma=2592000;
Alt-Svc: h2=":443"; ma=2592000; persist=1
Alt-Svc: h2="alt.example.com:443", h2=":443"
Alt-Svc: h3-25=":443"; ma=3600, h2=":443"; ma=3600
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Alt-Svc`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Alt-Svc#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Alt-Svc`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Alt-Svc#browser_compatibility>_

## See also

- [Alternative Services](https://mnot.net/blog/2016/alt-svc) by HTTP Working Group chair, Mark Nottingham (2016)
