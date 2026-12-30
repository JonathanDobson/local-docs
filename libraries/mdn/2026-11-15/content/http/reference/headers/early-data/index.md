---
title: Early-Data header
short-title: Early-Data
slug: Web/HTTP/Reference/Headers/Early-Data
page-type: http-header
status:
  - experimental
browser-compat: http.headers.Early-Data
sidebar: http
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The HTTP **`Early-Data`** request header is set by an intermediary to indicate that the request has been conveyed in TLS early data, and also indicates that the intermediary understands the `425 Too Early` status code.

If a client has interacted with a server recently, early data (also known as zero round-trip time (0-RTT) data) allows the client to send data to a server in the first round trip of a connection, without waiting for the TLS [handshake](/en-US/docs/Glossary/TCP_handshake) to complete.
This reduces latency for repeat connections between a client and server, but has security implications, as early data is susceptible to replay attacks.

The `Early-Data` header is **not** set by the originator of the request (i.e., a browser).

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
Early-Data: 1
```

## Examples

### A GET request with an Early-Data header

A client that wants to use early data can send HTTP requests immediately after sending the TLS `ClientHello`.
Sending a request in early data implies that the client is willing to retry a request in response to a `425 Too Early` status code, so the `Early-Data` header is not included:

```http
GET /resource HTTP/1.1
Host: example.com
```

An intermediary that forwards a request prior to the completion of the TLS handshake with its client sends it with the `Early-Data` header set to `1`:

```http
GET /resource HTTP/1.1
Host: example.com
Early-Data: 1
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Early-Data`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Early-Data#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Early-Data`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Early-Data#browser_compatibility>_

## See also

- `425 Too Early`
- [Replay Attacks on 0-RTT](https://www.rfc-editor.org/info/rfc8446/#appendix-E.5)
