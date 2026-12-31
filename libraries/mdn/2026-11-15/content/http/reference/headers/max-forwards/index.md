---
title: Max-Forwards header
short-title: Max-Forwards
slug: Web/HTTP/Reference/Headers/Max-Forwards
page-type: http-header
spec-urls: https://httpwg.org/specs/rfc9110.html#field.max-forwards
sidebar: http
---

The HTTP **`Max-Forwards`** request header is used with the `TRACE` and `OPTIONS` method to limit the number of nodes (usually proxies) that the request goes through.

Its value is an integer indicating the _maximum amount_ of nodes it must visit.
At each node, the value is decremented and the request is forwarded to the next node until the destination is reached or the received value of `Max-Forwards` is zero.
The request is then sent back (excluding sensitive headers where appropriate) as the body of a `200` response.
This allows the client to see what is being received at the other end of the request chain (the `Via` header is of particular interest) for testing or diagnostic purposes.

If the `Max-Forwards` header is not present in a `TRACE` or `OPTIONS` request, a node will assume that there is no maximum number of forwards.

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
Max-Forwards: <integer>
```

## Examples

```http
Max-Forwards: 0
Max-Forwards: 10
```

## Specifications

Specifications: <https://httpwg.org/specs/rfc9110.html#field.max-forwards>

## Browser compatibility

This feature is neither targeted at, nor implemented in, browsers.

## See also

- `TRACE` method
- `OPTIONS` method
- `405 Method Not Allowed`
