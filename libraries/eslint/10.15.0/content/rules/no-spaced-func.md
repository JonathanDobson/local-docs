---
title: no-spaced-func
rule_type: layout
---

# no-spaced-func

Disallow spacing between function identifiers and their applications (deprecated)

- **Rule type:** `layout`
- 🔧 **Fixable** (`whitespace`): Some problems reported by this rule are automatically fixable by the `--fix` [command line option](../use/command-line-interface#--fix)

> **Important:** This rule was **deprecated** in ESLint v3.3.0. It will be removed in **v11.0.0**. Please use the [corresponding rule](https://eslint.style/rules/function-call-spacing) in [@stylistic/eslint-plugin](https://eslint.style). [Learn more](https://eslint.org/blog/2016/08/eslint-v3.3.0-released/#deprecated-rules)

While it's possible to have whitespace between the name of a function and the parentheses that execute it, such patterns tend to look more like errors.

## Rule Details

This rule disallows spacing between function identifiers and their applications.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-spaced-func: "error"*/

fn ()

fn
()
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-spaced-func: "error"*/

fn()
```

:::

## Version

This rule was introduced in ESLint v0.1.2.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-spaced-func.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-spaced-func.js)
