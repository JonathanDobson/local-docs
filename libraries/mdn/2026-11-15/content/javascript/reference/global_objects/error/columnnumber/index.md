---
title: "Error: columnNumber"
short-title: columnNumber
slug: Web/JavaScript/Reference/Global_Objects/Error/columnNumber
page-type: javascript-instance-data-property
status:
  - non-standard
browser-compat: javascript.builtins.Error.columnNumber
sidebar: jsref
---

> **Non-standard:** this feature is not on a standards track.

The **`columnNumber`** data property of an `Error` instance contains the column number in the line of the file that raised this error.

## Value

A positive integer.

_Property attributes: writable: yes, enumerable: no, configurable: yes_

## Examples

### Using columnNumber

```js
try {
  throw new Error("Could not parse input");
} catch (err) {
  console.log(err.columnNumber); // 9
}
```

## Specifications

Not part of any standard.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `javascript.builtins.Error.columnNumber`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/columnNumber#browser_compatibility>_

## See also

- `Error.prototype.stack`
- `Error.prototype.lineNumber`
- `Error.prototype.fileName`
