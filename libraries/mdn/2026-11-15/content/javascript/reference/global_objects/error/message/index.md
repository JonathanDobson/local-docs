---
title: "Error: message"
short-title: message
slug: Web/JavaScript/Reference/Global_Objects/Error/message
page-type: javascript-instance-data-property
browser-compat: javascript.builtins.Error.message
sidebar: jsref
---

The **`message`** data property of an `Error` instance is a human-readable description of the error.

## Value

A string corresponding to the value passed to the [`Error()`](/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/Error) constructor as the first argument.

_Property attributes: writable: yes, enumerable: no, configurable: yes_

## Description

This property contains a brief description of the error if one is available or has been set. The `message` property combined with the `name` property is used by the `Error.prototype.toString()` method to create a string representation of the Error.

By default, the `message` property is an empty string, but this behavior can be overridden for an instance by specifying a message as the first argument to the `Error` constructor.

## Examples

### Throwing a custom error

```js
const e = new Error("Could not parse input");
// e.message is 'Could not parse input'
throw e;
```

## Specifications

_The specification table is generated from browser-compat data and is not included in this offline copy (browser-compat key: `javascript.builtins.Error.message`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/message#specifications>_

## Browser compatibility

_Browser compatibility data is not included in this offline copy (browser-compat key: `javascript.builtins.Error.message`); see the live page: <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/message#browser_compatibility>_

## See also

- `Error.prototype.name`
- `Error.prototype.toString()`
