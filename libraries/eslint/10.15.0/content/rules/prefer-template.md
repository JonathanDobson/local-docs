---
title: prefer-template
rule_type: suggestion
related_rules:
- no-useless-concat
---

# prefer-template

Require template literals instead of string concatenation

- **Rule type:** `suggestion`
- 🔧 **Fixable** (`code`): Some problems reported by this rule are automatically fixable by the `--fix` [command line option](../use/command-line-interface#--fix)
- ❄️ **Frozen:** This rule is currently frozen and is not accepting feature requests.

In ES2015 (ES6), we can use template literals instead of string concatenation.

```js
const str = "Hello, " + name + "!";
```

```js
const str = `Hello, ${name}!`;
```

## Rule Details

This rule is aimed to flag usage of `+` operators with strings.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint prefer-template: "error"*/

const str = "Hello, " + name + "!";
const str1 = "Time: " + (12 * 60 * 60 * 1000);
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint prefer-template: "error"*/

const str = "Hello World!";
const str1 = `Hello, ${name}!`;
const str2 = `Time: ${12 * 60 * 60 * 1000}`;

// This is reported by `no-useless-concat`.
const str4 = "Hello, " + "World!";
```

:::

## Options

This rule has no options.

## When Not To Use It

This rule should not be used in ES3/5 environments.

In ES2015 (ES6) or later, if you don't want to be notified about string concatenation, you can safely disable this rule.

## Related Rules

- [no-useless-concat](no-useless-concat)

## Version

This rule was introduced in ESLint v1.2.0.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/prefer-template.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/prefer-template.js)
