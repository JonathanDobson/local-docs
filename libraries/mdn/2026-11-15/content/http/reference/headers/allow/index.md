---
title: Allow header
short-title: Allow
slug: Web/HTTP/Reference/Headers/Allow
page-type: http-header
spec-urls: https://httpwg.org/specs/rfc9110.html#field.allow
sidebar: http
---

The HTTP **`Allow`** response header lists the set of [request methods](/en-US/docs/Web/HTTP/Reference/Methods) supported by a resource.
This header must be sent if the server responds with a `405 Method Not Allowed` status code to indicate which request methods can be used instead.
An empty `Allow` value indicates that the resource allows no request methods, which might occur temporarily for a given resource.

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
Allow: <http-methods>
```

## Directives

- `<http-methods>`
  - : A comma-separated list of allowed request methods supported by a resource.

## Examples

```http
Allow: GET, POST, HEAD
```

## Specifications

Specifications: <https://httpwg.org/specs/rfc9110.html#field.allow>

## See also

- `405 Method Not Allowed` status code
- `Server`
- `OPTIONS`
