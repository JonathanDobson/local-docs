---
title: "Storage: clear() method"
short-title: clear()
slug: Web/API/Storage/clear
page-type: web-api-instance-method
browser-compat: api.Storage.clear
---

The **`clear()`** method of the `Storage`
interface clears all keys stored in a given `Storage` object.

## Syntax

```js-nolint
clear()
```

### Parameters

None.

### Return value

None (`undefined`).

## Examples

The following function creates three data entries in local storage, and then deletes
them by using `clear()`.

```js
function populateStorage() {
  localStorage.setItem("bgcolor", "red");
  localStorage.setItem("font", "Helvetica");
  localStorage.setItem("image", "miGato.png");

  localStorage.clear();
}
```

> [!NOTE]
> For a real-world example, see our [Web Storage Demo](https://mdn.github.io/dom-examples/web-storage/).

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `api.Storage.clear`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Storage/clear#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `api.Storage.clear`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/API/Storage/clear#browser_compatibility>_

## See also

[Using the Web Storage API](/en-US/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API)
