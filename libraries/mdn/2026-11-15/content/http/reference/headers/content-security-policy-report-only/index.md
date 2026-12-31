---
title: Content-Security-Policy-Report-Only header
short-title: Content-Security-Policy-Report-Only
slug: Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only
page-type: http-header
browser-compat: http.headers.Content-Security-Policy-Report-Only
sidebar: http
---

The HTTP **`Content-Security-Policy-Report-Only`** response header helps to monitor Content Security Policy (CSP) violations and their effects without enforcing the security policies.
This header allows you to test or repair violations before a specific `Content-Security-Policy` is applied and enforced.

The CSP `report-to` directive must be specified for reports to be sent: if not, the operation won't have any effect.

Violations of the policy may be reported using the [Reporting API](/en-US/docs/Web/API/Reporting_API).
Reports can be observed in the page for which the policy is being enforced, using a [`ReportingObserver`](/en-US/docs/Web/API/ReportingObserver), and sent to server endpoints defined in a `Reporting-Endpoints` HTTP response header and selected using the CSP `report-to` directive.
For more information see `CSPViolationReport`.

For more information, see our [Content Security Policy (CSP)](/en-US/docs/Web/HTTP/Guides/CSP) guide.

> [!NOTE]
> The header can also be used with the deprecated `report-uri` directive (this is being replaced by `report-to`).
> The usage and resulting report syntax is slightly different; see the `report-uri` topic for more details.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>Response header</td>
    </tr>
    <tr>
      <th colspan="2" scope="row">
        This header is not supported inside a `<meta>` element.
      </th>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy-Report-Only: <policy-directive>; …; <policy-directive>; report-to <endpoint-name>
```

## Directives

The `Content-Security-Policy-Report-Only` header supports all `Content-Security-Policy` directives except `sandbox`, which is ignored.

> [!NOTE]
> The CSP `report-to` directive should be used with this header or it will have no effect.

## Examples

### Using Content-Security-Policy-Report-Only to send CSP reports

To use the `report-to` directive, you first need to define a corresponding endpoint using the `Reporting-Endpoints` response header.
In the example below, we define a single endpoint named `csp-endpoint`.

```http
Reporting-Endpoints: csp-endpoint="https://example.com/csp-reports"
```

We can then define the destination of the report using `report-to` and `report-uri`, as shown below.
Note that this particular report would be triggered if the page loaded resources insecurely, or from inline code.

```http
Content-Security-Policy-Report-Only: default-src https:;
  report-uri /csp-report-url/;
  report-to csp-endpoint;
```

> [!NOTE]
> The `report-to` directive is preferred over the deprecated `report-uri`, but we declare both because `report-to` does not yet have full cross-browser support.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Content-Security-Policy-Report-Only`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Content-Security-Policy-Report-Only`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy-Report-Only#browser_compatibility>_

## See also

- `Content-Security-Policy`
- CSP `report-to` directive
- `Reporting-Endpoints`
- `CSPViolationReport`
- CSP `report-uri` directive _(deprecated)_
- [Reporting API](/en-US/docs/Web/API/Reporting_API).
