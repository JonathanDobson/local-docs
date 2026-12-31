---
title: Host header
short-title: Host
slug: Web/HTTP/Reference/Headers/Host
page-type: http-header
browser-compat: http.headers.Host
sidebar: http
---

The HTTP **`Host`** request header specifies the host and port number of the server to which the request is being sent.

If no port is included, the default port for the service requested is implied (e.g., `443` for an HTTPS URL, and `80` for an HTTP URL).

A `Host` header field must be sent in all HTTP/1.1 request messages.
A `400 Bad Request` status code may be sent to any HTTP/1.1 request message that lacks or contains more than one `Host` header field.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>Request header</td>
    </tr>
    <tr>
      <th scope="row">Forbidden request header</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Host: <host>:<port>
```

## Directives

- `<host>`
  - : The domain name of the server (for virtual hosting).
- `<port>` _(optional)_
  - : TCP port number on which the server is listening.

## Examples

```http
Host: developer.mozilla.org
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Host`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Host`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host#browser_compatibility>_

## See also

- `400`
- `<base>`
