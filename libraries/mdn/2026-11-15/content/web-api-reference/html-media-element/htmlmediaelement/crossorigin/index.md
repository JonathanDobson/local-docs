---
title: "HTMLMediaElement: crossOrigin property"
short-title: crossOrigin
slug: Web/API/HTMLMediaElement/crossOrigin
page-type: web-api-instance-property
browser-compat: api.HTMLMediaElement.crossOrigin
---

The **`HTMLMediaElement.crossOrigin`** property is the CORS setting for this media element. See [CORS settings attributes](/en-US/docs/Web/HTML/Reference/Attributes/crossorigin) for details.

## Value

A string of a keyword specifying the CORS mode to use when fetching the resource. Possible values are:

- `anonymous` or the empty string (`""`)
  - : Requests sent by the `HTMLMediaElement` will use the `cors` mode and the `same-origin` credentials mode. This means that CORS is enabled and credentials are sent _if_ the resource is fetched from the same origin from which the document was loaded.
- `use-credentials`
  - : Requests sent by the `HTMLMediaElement` will use the `cors` mode and the `include` credentials mode. All resources requests by the element will use CORS, regardless of what domain the fetch is from.

If the `crossOrigin` property is specified with any other value, it is the same as specifying as the `anonymous`.

If the `crossOrigin` property is not specified, the resource is fetched without CORS (the `no-cors` mode and the `same-origin` credentials mode).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.crossOrigin`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/crossOrigin#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.HTMLMediaElement.crossOrigin`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/crossOrigin#browser_compatibility>_

## See also

- `HTMLImageElement.crossOrigin`
- `HTMLLinkElement.crossOrigin`
- `HTMLScriptElement.crossOrigin`
