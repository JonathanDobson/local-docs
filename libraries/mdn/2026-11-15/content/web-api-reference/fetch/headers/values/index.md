---
title: "Headers: values() method"
short-title: values()
slug: Web/API/Headers/values
page-type: web-api-instance-method
browser-compat: api.Headers.values
---

> **Note:** This feature is available in Web Workers.

The **`Headers.values()`** method returns an
`iterator` allowing you to go through all values contained
in this object. The values are `String` objects.

## Syntax

```js-nolint
values()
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

// Display the values
for (const value of myHeaders.values()) {
  console.log(value);
}
```

The result is:

```plain
text/xml
Accept-Language
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Headers.values`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Headers/values#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Headers.values`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Headers/values#browser_compatibility>_

## See also

- [ServiceWorker API](/en-US/docs/Web/API/Service_Worker_API)
- [HTTP access control (CORS)](/en-US/docs/Web/HTTP/Guides/CORS)
- [HTTP](/en-US/docs/Web/HTTP)
