---
title: "Error: lineNumber"
short-title: lineNumber
slug: Web/JavaScript/Reference/Global_Objects/Error/lineNumber
page-type: javascript-instance-data-property
status:
  - non-standard
browser-compat: javascript.builtins.Error.lineNumber
sidebar: jsref
---

> **Non-standard:** this feature is not on a standards track.

The **`lineNumber`** data property of an `Error` instance contains the line number in the file that raised this error.

## Value

A positive integer.

_Property attributes: writable: yes, enumerable: no, configurable: yes_

## Examples

### Using lineNumber

```js
try {
  throw new Error("Could not parse input");
} catch (err) {
  console.log(err.lineNumber); // 2
}
```

### Alternative example using error event

```js
window.addEventListener("error", (e) => {
  console.log(e.lineNumber); // 5
});
const e = new Error("Could not parse input");
throw e;
```

This is not a standard feature and lacks widespread support. See the browser compatibility table below.

## Specifications

Not part of any standard.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `javascript.builtins.Error.lineNumber`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/lineNumber#browser_compatibility>_

## See also

- `Error.prototype.stack`
- `Error.prototype.columnNumber`
- `Error.prototype.fileName`
