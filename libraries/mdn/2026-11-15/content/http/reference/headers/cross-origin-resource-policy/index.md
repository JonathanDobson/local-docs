---
title: Cross-Origin-Resource-Policy (CORP) header
short-title: Cross-Origin-Resource-Policy
slug: Web/HTTP/Reference/Headers/Cross-Origin-Resource-Policy
page-type: http-header
browser-compat: http.headers.Cross-Origin-Resource-Policy
sidebar: http
---

The HTTP **`Cross-Origin-Resource-Policy`** response header (CORP) indicates that the browser should block [`no-cors`](/en-US/docs/Web/API/RequestInit#no-cors) cross-origin or cross-site requests to the given resource.

It specifies resource owner's policy for what sites/origins should be allowed to load this resource.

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
Cross-Origin-Resource-Policy: same-site | same-origin | cross-origin
```

### Directives

- `same-site`
  - : Resources can only be loaded from the same site.

- `same-origin`
  - : Resources can only be loaded from the same origin.

- `cross-origin`
  - : Resources can be loaded by any other origin/website.

## Examples

For more examples, see https://resourcepolicy.fyi/.

### Disallowing cross-origin no-cors requests

The `Cross-Origin-Resource-Policy` header below will cause compatible user agents to disallow cross-origin no-cors requests:

```http
Cross-Origin-Resource-Policy: same-origin
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Cross-Origin-Resource-Policy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Resource-Policy#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Cross-Origin-Resource-Policy`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Resource-Policy#browser_compatibility>_

## See also

- [Cross-Origin Resource Policy (CORP) explainer](/en-US/docs/Web/Security/Practical_implementation_guides/CORP)
- [Consider deploying Cross-Origin Resource Policy](https://resourcepolicy.fyi/)
- `Cross-Origin-Embedder-Policy`
- `Access-Control-Allow-Origin`
