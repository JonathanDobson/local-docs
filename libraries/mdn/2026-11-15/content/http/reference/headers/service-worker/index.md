---
title: Service-Worker header
short-title: Service-Worker
slug: Web/HTTP/Reference/Headers/Service-Worker
page-type: http-header
browser-compat: http.headers.Service-Worker
sidebar: http
---

The HTTP **`Service-Worker`** request header is included in fetches for a service worker's script resource.
This header helps administrators log service worker script requests for monitoring purposes.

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
Service-Worker: script
```

## Directives

- `script`
  - : A value indicating that this is a script.
    This is the only allowed directive for this header.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Service-Worker`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Service-Worker`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Service-Worker#browser_compatibility>_

## See also

- `Service-Worker-Allowed` header
- [Service worker API](/en-US/docs/Web/API/Service_Worker_API)
