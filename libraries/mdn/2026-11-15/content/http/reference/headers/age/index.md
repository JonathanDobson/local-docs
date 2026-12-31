---
title: Age header
short-title: Age
slug: Web/HTTP/Reference/Headers/Age
page-type: http-header
browser-compat: http.headers.Age
sidebar: http
---

The HTTP **`Age`** response header indicates the time in seconds for which an object was in a proxy cache.

The header value is usually close to zero.
If the value is `0`, the object was probably fetched from the origin server; otherwise, the value is usually calculated as a difference between the proxy's current date and the `Date` general header included in the HTTP response.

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
Age: <delta-seconds>
```

## Directives

- `<delta-seconds>`
  - : A non-negative integer that represents the time in seconds for which the object was in a proxy cache.

## Examples

```http
Age: 24
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Age`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Age#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Age`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Age#browser_compatibility>_

## See also

- `Cache-Control`
- `Expires`
