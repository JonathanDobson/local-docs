---
title: Retry-After header
short-title: Retry-After
slug: Web/HTTP/Reference/Headers/Retry-After
page-type: http-header
browser-compat: http.headers.Retry-After
sidebar: http
---

The HTTP **`Retry-After`** response header indicates how long the user agent should wait before making a follow-up request.
There are three main cases this header is used:

- In a `503 Service Unavailable` response, this indicates how long the service is expected to be unavailable.
- In a `429 Too Many Requests` response, this indicates how long to wait before making a new request.
- In a redirect response, such as `301 Moved Permanently`, this indicates the minimum time that the user agent is asked to wait before issuing the redirected request.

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
Retry-After: <http-date>
Retry-After: <delay-seconds>
```

## Directives

- `<http-date>`
  - : A date after which to retry. See the `Date` header for more details
    on the HTTP date format.
- `<delay-seconds>`
  - : A non-negative decimal integer indicating the seconds to delay after the response is
    received.

## Examples

### Dealing with scheduled downtime

Support for the `Retry-After` header on both clients and servers is still
inconsistent. However, some crawlers and spiders, like the Googlebot, honor the
`Retry-After` header. It is useful to send it along with a `503` response, so that search engines will keep
indexing your site when the downtime is over.

```http
Retry-After: Wed, 21 Oct 2015 07:28:00 GMT
Retry-After: 120
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Retry-After`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Retry-After`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After#browser_compatibility>_

## See also

- `503 Service Unavailable`
- `301 Moved Permanently`
- [How to deal with planned site downtime](https://developers.google.com/search/blog/2011/01/how-to-deal-with-planned-site-downtime) on developers.google.com (2011)
