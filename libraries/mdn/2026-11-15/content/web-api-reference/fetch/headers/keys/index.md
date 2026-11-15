---
title: "Headers: keys() method"
short-title: keys()
slug: Web/API/Headers/keys
page-type: web-api-instance-method
browser-compat: api.Headers.keys
---

> **Note:** This feature is available in Web Workers.

The **`Headers.keys()`** method returns an
`iterator` allowing you to go through all keys contained
in this object. The keys are `String` objects.

## Syntax

```js-nolint
keys()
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

// Display the keys
for (const key of myHeaders.keys()) {
  console.log(key);
}
```

The result is:

```plain
content-type
vary
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Headers.keys`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Headers/keys#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Headers.keys`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Headers/keys#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
