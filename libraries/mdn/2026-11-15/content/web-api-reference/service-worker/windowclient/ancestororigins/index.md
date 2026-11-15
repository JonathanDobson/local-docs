---
title: "WindowClient: ancestorOrigins property"
short-title: ancestorOrigins
slug: Web/API/WindowClient/ancestorOrigins
page-type: web-api-instance-property
status:
  - experimental
browser-compat: api.WindowClient.ancestorOrigins
---

> **Experimental:** this is an experimental technology. Check browser compatibility before using it in production.

> **Note:** This feature is only available in Service Workers.

The **`ancestorOrigins`** read-only property of the `WindowClient` interface is an array of strings listing the origins of all ancestors of the browsing context represented by this `WindowClient` in reverse order.

The first element in the array is the origin of this window's parent, and the last element is the origin of the top-level browsing context. If this window is itself a top-level browsing context, then `ancestorOrigins` is an empty array.

> [!NOTE]
> The [`referrerpolicy`](/en-US/docs/Web/HTML/Reference/Elements/iframe#referrerpolicy) attribute of an embedding `<iframe>` affects this list. Setting `referrerpolicy` to `no-referrer`, or to `same-origin` when the framed document is cross-origin, redacts the origin of the document containing the `<iframe>` from the `ancestorOrigins` list of the framed document. The origin is replaced with an opaque origin, which serializes as `"null"`.

## Value

An array of strings.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WindowClient.ancestorOrigins`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/ancestorOrigins#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WindowClient.ancestorOrigins`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/ancestorOrigins#browser_compatibility>_
