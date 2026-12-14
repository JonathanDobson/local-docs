---
title: "Headers: entries() method"
short-title: entries()
slug: Web/API/Headers/entries
page-type: web-api-instance-method
browser-compat: api.Headers.entries
---

> **Note:** This feature is available in Web Workers.

The **`Headers.entries()`** method returns an
`iterator` allowing you to go through all key/value pairs
contained in this object. Both the key and value of each pair are
`String` objects.

## Syntax

```js-nolint
entries()
```

### Parameters

None.

### Return value

Returns an `iterator`.

## Examples

```js
// Create a test Headers object
const myHeaders = new Headers();
myHeaders.append("Content-Type", "text/xml");
myHeaders.append("Vary", "Accept-Language");

// Display the key/value pairs
for (const pair of myHeaders.entries()) {
  console.log(`${pair[0]}: ${pair[1]}`);
}
```

The result is:

```plain
content-type: text/xml
vary: Accept-Language
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Headers.entries`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Headers/entries#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Headers.entries`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Headers/entries#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
