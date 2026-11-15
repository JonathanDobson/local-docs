---
title: prefer-exponentiation-operator
rule_type: suggestion
further_reading:
- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Exponentiation
- https://bugs.chromium.org/p/v8/issues/detail?id=5848
---

# prefer-exponentiation-operator

Disallow the use of `Math.pow` in favor of the `**` operator

- **Rule type:** `suggestion`
- 🔧 **Fixable** (`code`): Some problems reported by this rule are automatically fixable by the `--fix` [command line option](../use/command-line-interface#--fix)
- ❄️ **Frozen:** This rule is currently frozen and is not accepting feature requests.

Introduced in ES2016, the infix exponentiation operator `**` is an alternative for the standard `Math.pow` function.

Infix notation is considered to be more readable and thus more preferable than the function notation.

## Rule Details

This rule disallows calls to `Math.pow` and suggests using the `**` operator instead.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint prefer-exponentiation-operator: "error"*/

const foo = Math.pow(2, 8);

const bar = Math.pow(a, b);

let baz = Math.pow(a + b, c + d);

let quux = Math.pow(-1, n);
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint prefer-exponentiation-operator: "error"*/

const foo = 2 ** 8;

const bar = a ** b;

let baz = (a + b) ** (c + d);

let quux = (-1) ** n;
```

:::

## Options

This rule has no options.

## When Not To Use It

This rule should not be used unless ES2016 is supported in your codebase.

## Version

This rule was introduced in ESLint v6.7.0.

## Further Reading

- [Exponentiation (**) - JavaScript | MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Exponentiation) — The exponentiation operator (**) returns the result of raising the first operand to the power of the second operand. It is equivalent to Math.pow, except it also accepts BigInts as operands.
- [5848 - v8 - V8 JavaScript Engine - Monorail](https://bugs.chromium.org/p/v8/issues/detail?id=5848)

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/prefer-exponentiation-operator.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/prefer-exponentiation-operator.js)
