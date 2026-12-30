---
title: "FormData: values() method"
short-title: values()
slug: Web/API/FormData/values
page-type: web-api-instance-method
browser-compat: api.FormData.values
---

> **Note:** This feature is available in Web Workers.

The **`FormData.values()`** method returns an [iterator](/en-US/docs/Web/JavaScript/Reference/Iteration_protocols) which iterates through all values contained in the `FormData`. The values are strings or `Blob` objects.

> [!NOTE]
> `FormData` keys are not necessarily unique. A form can contain multiple elements with the same name, so values sharing one key each appear while iterating. To retrieve all values associated with a single key, use the `getAll()` method (or `get()` for only the first value).

## Syntax

```js-nolint
values()
```

### Parameters

None.

### Return value

An [`iterator`](/en-US/docs/Web/JavaScript/Reference/Iteration_protocols) of `FormData`'s values.

## Examples

```js
const formData = new FormData();
formData.append("key1", "value1");
formData.append("key2", "value2");

// Display the values
for (const value of formData.values()) {
  console.log(value);
}
```

The result is:

```plain
value1
value2
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FormData.values`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/values#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FormData.values`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/values#browser_compatibility>_

## See also

- [Using FormData objects](/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects)
- `<Form>`
