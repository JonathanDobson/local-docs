---
title: require-yield
rule_type: suggestion
related_rules:
- require-await
---

# require-yield

Require generator functions to contain `yield`

- **Rule type:** `suggestion`
- ✅ **Recommended:** Using the recommended config from @eslint/js in a [configuration file](../use/configure/configuration-files#use-predefined-configurations) enables this rule

## Rule Details

This rule generates warnings for generator functions that do not have the `yield` keyword.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint require-yield: "error"*/

function* foo() {
  return 10;
}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint require-yield: "error"*/

function* foo() {
  yield 5;
  return 10;
}

function bar() {
  return 10;
}

// This rule does not warn on empty generator functions.
function* baz() { }
```

:::

## Options

This rule has no options.

## When Not To Use It

If you don't want to notify generator functions that have no `yield` expression, then it's safe to disable this rule.

## Related Rules

- [require-await](require-await)

## Version

This rule was introduced in ESLint v1.0.0-rc-1.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/require-yield.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/require-yield.js)
