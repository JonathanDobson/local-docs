---
title: no-new-symbol
rule_type: problem
handled_by_typescript: true
further_reading:
- https://www.ecma-international.org/ecma-262/6.0/#sec-symbol-objects
---

# no-new-symbol

Disallow `new` operators with the `Symbol` object

- **Rule type:** `problem`

> **Important:** This rule was **deprecated** in ESLint v9.0.0. It will be removed in **v11.0.0**. Please replace the rule with [no-new-native-nonconstructor](no-new-native-nonconstructor). [Learn more](https://eslint.org/docs/latest/use/migrate-to-9.0.0#eslint-recommended)

`Symbol` is not intended to be used with the `new` operator, but to be called as a function.

```js
var foo = new Symbol("foo");
```

This throws a `TypeError` exception.

## Rule Details

This rule is aimed at preventing the accidental calling of `Symbol` with the `new` operator.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-new-symbol: "error"*/

var foo = new Symbol('foo');
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-new-symbol: "error"*/

var foo = Symbol('foo');

// Ignores shadowed Symbol.
function bar(Symbol) {
    const baz = new Symbol("baz");
}

```

:::

## When Not To Use It

This rule should not be used in ES3/5 environments.

## Handled by TypeScript

It is safe to disable this rule when using TypeScript because TypeScript's compiler enforces this check.

## Version

This rule was introduced in ESLint v2.0.0-beta.1.

## Further Reading

- [ECMAScript 2015 Language Specification – ECMA-262 6th Edition](https://www.ecma-international.org/ecma-262/6.0/#sec-symbol-objects)

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-new-symbol.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-new-symbol.js)
