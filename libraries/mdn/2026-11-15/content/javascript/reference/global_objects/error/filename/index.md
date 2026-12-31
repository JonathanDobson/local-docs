---
title: "Error: fileName"
short-title: fileName
slug: Web/JavaScript/Reference/Global_Objects/Error/fileName
page-type: javascript-instance-data-property
status:
  - non-standard
browser-compat: javascript.builtins.Error.fileName
sidebar: jsref
---

> **Non-standard:** this feature is not on a standards track.

The **`fileName`** data property of an `Error` instance contains the path to the file that raised this error.

## Value

A string.

_Property attributes: writable: yes, enumerable: no, configurable: yes_

## Description

This non-standard property contains the path to the file that raised this error. If called from a debugger context, the Firefox Developer Tools for example, "debugger eval code" is returned.

## Examples

### Using fileName

```js
const e = new Error("Could not parse input");
throw e;
// e.fileName could look like "file:///C:/example.html"
```

## Specifications

Not part of any standard.

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `javascript.builtins.Error.fileName`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/fileName#browser_compatibility>_

## See also

- `Error.prototype.stack`
- `Error.prototype.columnNumber`
- `Error.prototype.lineNumber`
