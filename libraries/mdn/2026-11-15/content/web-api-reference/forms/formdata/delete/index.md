---
title: "FormData: delete() method"
short-title: delete()
slug: Web/API/FormData/delete
page-type: web-api-instance-method
browser-compat: api.FormData.delete
---

> **Note:** This feature is available in Web Workers.

The **`delete()`** method of the `FormData` interface deletes a key and its value(s) from a `FormData` object.

## Syntax

```js-nolint
delete(name)
```

### Parameters

- `name`
  - : The name of the key you want to delete.

### Return value

None (`undefined`).

## Examples

You can delete a key and its values using `delete()`:

```js
formData.delete("username");
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FormData.delete`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/delete#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FormData.delete`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/delete#browser_compatibility>_

## See also

- [Using FormData objects](/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects)
- `<Form>`
