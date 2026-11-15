---
title: symbol-description
rule_type: suggestion
further_reading:
- https://www.ecma-international.org/ecma-262/6.0/#sec-symbol-description
---

# symbol-description

Require symbol descriptions

- **Rule type:** `suggestion`

The `Symbol` function may have an optional description:

```js
const foo = Symbol("some description");

const someString = "some description";
const bar = Symbol(someString);
```

Using `description` promotes easier debugging: when a symbol is logged the description is used:

```js
const foo = Symbol("some description");

> console.log(foo);
// Symbol(some description)
```

It may facilitate identifying symbols when one is observed during debugging.

## Rule Details

This rules requires a description when creating symbols.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint symbol-description: "error"*/

const foo = Symbol();
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint symbol-description: "error"*/

const foo = Symbol("some description");

const someString = "some description";
const bar = Symbol(someString);
```

:::

## Options

This rule has no options.

## When Not To Use It

This rule should not be used in ES3/5 environments.
In addition, this rule can be safely turned off if you don't want to enforce presence of `description` when creating Symbols.

## Version

This rule was introduced in ESLint v3.4.0.

## Further Reading

- [ECMAScript 2015 Language Specification – ECMA-262 6th Edition](https://www.ecma-international.org/ecma-262/6.0/#sec-symbol-description)

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/symbol-description.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/symbol-description.js)
