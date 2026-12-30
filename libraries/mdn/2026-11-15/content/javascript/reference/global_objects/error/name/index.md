---
title: Error.prototype.name
short-title: name
slug: Web/JavaScript/Reference/Global_Objects/Error/name
page-type: javascript-instance-data-property
browser-compat: javascript.builtins.Error.name
sidebar: jsref
---

The **`name`** data property of `Error.prototype` is shared by all `Error` instances. It represents the name for the type of error. For `Error.prototype.name`, the initial value is `"Error"`. Subclasses like `TypeError` and `SyntaxError` provide their own `name` properties.

## Value

A string. For `Error.prototype.name`, the initial value is `"Error"`.

_Property attributes: writable: yes, enumerable: no, configurable: yes_

## Description

By default, `Error` instances are given the name "Error". The `name` property, in addition to the `message` property, is used by the `Error.prototype.toString()` method to create a string representation of the error.

## Examples

### Throwing a custom error

```js
const e = new Error("Malformed input"); // e.name is 'Error'

e.name = "ParseError";
throw e;
// e.toString() would return 'ParseError: Malformed input'
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `javascript.builtins.Error.name`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/name#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `javascript.builtins.Error.name`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/name#browser_compatibility>_

## See also

- `Error.prototype.message`
- `Error.prototype.toString()`
