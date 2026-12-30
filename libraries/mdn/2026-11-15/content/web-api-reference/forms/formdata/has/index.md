---
title: "FormData: has() method"
short-title: has()
slug: Web/API/FormData/has
page-type: web-api-instance-method
browser-compat: api.FormData.has
---

> **Note:** This feature is available in Web Workers.

The **`has()`** method of the `FormData` interface returns whether a `FormData` object contains a certain key.

## Syntax

```js-nolint
has(name)
```

### Parameters

- `name`
  - : A string representing the name of the key you want to test for.

### Return value

`true` if a key of `FormData` matches the specified `name`. Otherwise, `false`.

## Examples

The following snippet shows the results of testing for the existence of `username` in a `FormData` object, before and after appending a `username` value to it with `append()`:

```js
formData.has("username"); // Returns false
formData.append("username", "Chris");
formData.has("username"); // Returns true
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FormData.has`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/has#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FormData.has`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/has#browser_compatibility>_

## See also

- [Using FormData objects](/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects)
- `<Form>`
