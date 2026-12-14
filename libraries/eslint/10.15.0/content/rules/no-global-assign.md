---
title: no-global-assign
rule_type: suggestion
related_rules:
- no-extend-native
- no-redeclare
- no-shadow
---

# no-global-assign

Disallow assignments to native objects or read-only global variables

- **Rule type:** `suggestion`
- ✅ **Recommended:** Using the recommended config from @eslint/js in a [configuration file](../use/configure/configuration-files#use-predefined-configurations) enables this rule

JavaScript environments contain a number of built-in global variables, such as `window` in browsers and `process` in Node.js. In almost all cases, you don't want to assign a value to these global variables as doing so could result in losing access to important functionality. For example, you probably don't want to do this in browser code:

```js
window = {};
```

While examples such as `window` are obvious, there are often hundreds of built-in global objects provided by JavaScript environments. It can be hard to know if you're assigning to a global variable or not.

## Rule Details

This rule disallows modifications to read-only global variables.

ESLint has the capability to configure global variables as read-only.

See also: [Specify Globals](../use/configure/language-options#specify-globals)

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-global-assign: "error"*/

Object = null
undefined = 1
```

:::

::: incorrect

```js
/*eslint no-global-assign: "error"*/
/*global window:readonly*/

window = {}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-global-assign: "error"*/

a = 1
let b = 1
b = 2
```

:::

::: correct

```js
/*eslint no-global-assign: "error"*/
/*global onload:writable*/

onload = function() {}
```

:::

## Options

This rule accepts an `exceptions` option, which can be used to specify a list of builtins for which reassignments will be allowed:

```json
{
    "rules": {
        "no-global-assign": ["error", {"exceptions": ["Object"]}]
    }
}
```

## When Not To Use It

If you are trying to override one of the native objects.

## Related Rules

- [no-extend-native](no-extend-native)
- [no-redeclare](no-redeclare)
- [no-shadow](no-shadow)

## Version

This rule was introduced in ESLint v3.3.0.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-global-assign.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-global-assign.js)
