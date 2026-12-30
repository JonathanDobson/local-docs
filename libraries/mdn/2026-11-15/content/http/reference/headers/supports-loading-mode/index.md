---
title: Supports-Loading-Mode header
short-title: Supports-Loading-Mode
slug: Web/HTTP/Reference/Headers/Supports-Loading-Mode
page-type: http-header
status:
  - experimental
browser-compat: http.headers.Supports-Loading-Mode
sidebar: http
---

> **Secure context:** this feature is available only in secure contexts (HTTPS).

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

The HTTP **`Supports-Loading-Mode`** response header allows a response to opt-in to being loaded in a novel, higher-risk context that it would otherwise fail to be loaded in.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>Response header</td>
    </tr>
    <tr>
      <th scope="row">
        CORS-safelisted response header
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Supports-Loading-Mode: <client-hint-headers>
```

## Directives

The `Supports-Loading-Mode` header value is a list of one or more tokens, which can include the following values:

- `credentialed-prerender` _(experimental)_
  - : Indicates that a destination origin opts in to loading documents via cross-origin, same-site [prerendering](/en-US/docs/Web/API/Speculation_Rules_API#using_prerendering).
- `fenced-frame` _(experimental)_
  - : The response can be loaded inside a [fenced frame](/en-US/docs/Web/API/Fenced_frame_API). Without this explicit opt-in, all navigations inside of a fenced frame will fail.

## Examples

```http
Supports-Loading-Mode: fenced-frame
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `http.headers.Supports-Loading-Mode`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Supports-Loading-Mode#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `http.headers.Supports-Loading-Mode`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Supports-Loading-Mode#browser_compatibility>_

## See also

- [Fenced Frame API](/en-US/docs/Web/API/Fenced_frame_API)
- [Speculation Rules API](/en-US/docs/Web/API/Speculation_Rules_API)
- [Speculative loading](/en-US/docs/Web/Performance/Guides/Speculative_loading)
- [Prerender pages in Chrome for instant page navigations](https://developer.chrome.com/docs/web-platform/prerender-pages) on developer.chrome.com
