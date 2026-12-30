---
title: "FormData: getAll() method"
short-title: getAll()
slug: Web/API/FormData/getAll
page-type: web-api-instance-method
browser-compat: api.FormData.getAll
---

> **Note:** This feature is available in Web Workers.

The **`getAll()`** method of the `FormData` interface returns all the values associated with a given key from within a `FormData` object.

## Syntax

```js-nolint
getAll(name)
```

### Parameters

- `name`
  - : A string representing the name of the key you want to retrieve.

### Return value

An array of values whose key matches the specified `name`. Otherwise, an empty list.

## Examples

If we add two `username` values to a `FormData` using `append()`:

```js
formData.append("username", "Chris");
formData.append("username", "Bob");
```

The following `getAll()` method will return both `username` values in an array:

```js
formData.getAll("username"); // Returns ["Chris", "Bob"]
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FormData.getAll`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/getAll#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FormData.getAll`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/getAll#browser_compatibility>_

## See also

- [Using FormData objects](/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects)
- `<Form>`
