---
title: "FormData: entries() method"
short-title: entries()
slug: Web/API/FormData/entries
page-type: web-api-instance-method
browser-compat: api.FormData.entries
---

> **Note:** This feature is available in Web Workers.

The **`FormData.entries()`** method returns an [iterator](/en-US/docs/Web/JavaScript/Reference/Iteration_protocols) which iterates through all key/value pairs contained in the `FormData`. The key of each pair is a string, and the value is either a string or a `Blob`.

> [!NOTE]
> Unlike [`Map`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map) entries, `FormData` entries are not necessarily unique by key. A form can contain multiple elements with the same name, so the same key may appear in more than one pair while iterating. Past the first entry, the value may differ from the return value of `get()` which returns the first value associated with the key.

## Syntax

```js-nolint
entries()
```

### Parameters

None.

### Return value

An [iterator](/en-US/docs/Web/JavaScript/Reference/Iteration_protocols) of `FormData`'s key/value pairs.

## Examples

```js
formData.append("key1", "value1");
formData.append("key2", "value2");

// Display the key/value pairs
for (const pair of formData.entries()) {
  console.log(pair[0], pair[1]);
}
```

The result is:

```plain
key1 value1
key2 value2
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.FormData.entries`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/entries#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.FormData.entries`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/FormData/entries#browser_compatibility>_

## See also

- [Using FormData objects](/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects)
- `<Form>`
