---
title: no-new-require
rule_type: suggestion
---

# no-new-require

Disallow `new` operators with calls to `require`

- **Rule type:** `suggestion`

> **Important:** This rule was **deprecated** in ESLint v7.0.0. It will be removed in **v11.0.0**. Please use the [corresponding rule](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-new-require.md) in [eslint-plugin-n](https://github.com/eslint-community/eslint-plugin-n). [Learn more](https://eslint.org/docs/latest/use/migrating-to-7.0.0#deprecate-node-rules)

The `require` function is used to include modules that exist in separate files, such as:

```js
var appHeader = require('app-header');
```

Some modules return a constructor which can potentially lead to code such as:

```js
var appHeader = new require('app-header');
```

Unfortunately, this introduces a high potential for confusion since the code author likely meant to write:

```js
var appHeader = new (require('app-header'));
```

For this reason, it is usually best to disallow this particular expression.

## Rule Details

This rule aims to eliminate use of the `new require` expression.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-new-require: "error"*/

var appHeader = new require('app-header');
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-new-require: "error"*/

var AppHeader = require('app-header');
var appHeader = new AppHeader();
```

:::

## When Not To Use It

If you are using a custom implementation of `require` and your code will never be used in projects where a standard `require` (CommonJS, Node.js, AMD) is expected, you can safely turn this rule off.

## Version

This rule was introduced in ESLint v0.6.0.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-new-require.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-new-require.js)
