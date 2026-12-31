---
title: "FormData: get() method"
short-title: get()
slug: Web/API/FormData/get
page-type: web-api-instance-method
browser-compat: api.FormData.get
---

> **Note:** This feature is available in Web Workers.

The **`get()`** method of the `FormData` interface
returns the first value associated with a given key from within a `FormData`
object. If you expect multiple values and want all of them, use the
`getAll()` method instead.

## Syntax

```js-nolint
get(name)
```

### Parameters

- `name`
  - : A string representing the name of the key you want to retrieve.

### Return value

A value whose key matches the specified `name`. Otherwise, [`null`](/en-US/docs/Web/JavaScript/Reference/Operators/null).

## Examples

If we add two `username` values to a `FormData` using `append()`:

```js
formData.append("username", "Chris");
formData.append("username", "Bob");
```

The following `get()` method will only return the first `username` value:

```js
formData.get("username"); // Returns "Chris"
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FormData.get`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/get#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FormData.get`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/get#browser_compatibility>_

## See also

- [Using FormData objects](/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects)
- `<Form>`
