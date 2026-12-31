---
title: "Content-Security-Policy: style-src-attr directive"
short-title: style-src-attr
slug: Web/HTTP/Reference/Headers/Content-Security-Policy/style-src-attr
page-type: http-csp-directive
browser-compat: http.headers.Content-Security-Policy.style-src-attr
sidebar: http
---

The HTTP `Content-Security-Policy` (CSP) **`style-src-attr`** directive specifies valid sources for inline styles applied to individual DOM elements.

The directive does not set valid sources for `<style>` elements and `<link>` elements with `rel="stylesheet"`.
These are set using `style-src-elem` (and valid sources for all styles may be set with `style-src`).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">CSP version</th>
      <td>3</td>
    </tr>
    <tr>
      <th scope="row">Directive type</th>
      <td>Fetch directive</td>
    </tr>
    <tr>
      <th scope="row">`default-src` fallback</th>
      <td>
        <p>
          Yes.
          If this directive is absent, the user agent will look for the `style-src` directive, and if both of them are absent, fallback to <code>default-src</code> directive.
        </p>
      </td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: style-src-attr 'none';
Content-Security-Policy: style-src-attr <source-expression-list>;
```

This directive may have one of the following values:

- `'none'`
  - : No resources of this type may be loaded. The single quotes are mandatory.
- `<source-expression-list>`
  - : A space-separated list of _source expression_ values. Resources of this type may be loaded if they match any of the given source expressions. For this directive, the following source expression values are applicable:
    - [`'unsafe-hashes'`](/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy#unsafe-hashes)
    - [`'unsafe-inline'`](/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy#unsafe-inline)
    - [`'report-sample'`](/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy#report-sample)

`style-src-attr` can be used in conjunction with `style-src`:

```http
Content-Security-Policy: style-src <source>;
Content-Security-Policy: style-src-attr <source>;
```

## Examples

### Violation cases

Given this CSP header:

```http
Content-Security-Policy: style-src-attr 'none'
```

…the inline style applied to the element below will not be applied:

```html
<div style="display: inline">Foo</div>
```

The policy would also block any styles applied in JavaScript by setting the `style` attribute directly, or by setting `cssText`:

```js
document.querySelector("div").setAttribute("style", "display: inline");
document.querySelector("div").style.cssText = "display: inline";
```

Style properties that are set directly on the element's `style` property will not be blocked, allowing users to safely manipulate styles via JavaScript:

```js
document.querySelector("div").style.display = "inline";
```

Note that using JavaScript might independently be blocked using the `script-src` CSP directive.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Content-Security-Policy.style-src-attr`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src-attr#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Content-Security-Policy.style-src-attr`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src-attr#browser_compatibility>_

## See also

- `Content-Security-Policy`
- `style-src`
- `style-src-elem`
- `Link` header
- `<style>`, `<link>`
- `@import`
- `CSSStyleSheet.insertRule()`
- `CSSGroupingRule.insertRule()`
- `CSSStyleDeclaration.cssText`
