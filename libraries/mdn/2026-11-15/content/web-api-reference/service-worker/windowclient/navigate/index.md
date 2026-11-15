---
title: "WindowClient: navigate() method"
short-title: navigate()
slug: Web/API/WindowClient/navigate
page-type: web-api-instance-method
browser-compat: api.WindowClient.navigate
---

> **Note:** This feature is only available in Service Workers.

The **`navigate()`** method of the `WindowClient`
interface loads a specified URL into a controlled client page then returns a
`Promise` that resolves to the existing `WindowClient`.

## Syntax

```js-nolint
navigate(url)
```

### Parameters

- `url`
  - : The location to navigate to.

### Return value

A `Promise` that resolves to the existing `WindowClient` if the URL is from the same origin as the service worker, or `null` otherwise.

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.WindowClient.navigate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/navigate#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.WindowClient.navigate`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/navigate#browser_compatibility>_
