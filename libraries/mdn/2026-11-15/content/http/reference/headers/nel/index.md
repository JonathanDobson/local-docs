---
title: NEL header
short-title: NEL
slug: Web/HTTP/Reference/Headers/NEL
page-type: http-header
status:
  - experimental
browser-compat: http.headers.NEL
sidebar: http
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The HTTP **`NEL`** response header is used to configure network request logging.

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
NEL: { "report_to": "name_of_reporting_group", "max_age": 12345, "include_subdomains": false, "success_fraction": 0.0, "failure_fraction": 1.0 }
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.NEL`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/NEL#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.NEL`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/NEL#browser_compatibility>_

## See also

- [Network Error Logging (NEL) explainer](/en-US/docs/Web/HTTP/Guides/Network_Error_Logging)
