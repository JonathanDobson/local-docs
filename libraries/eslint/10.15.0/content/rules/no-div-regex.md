---
title: no-div-regex
rule_type: suggestion
related_rules:
- no-control-regex
- no-regex-spaces
---

# no-div-regex

Disallow equal signs explicitly at the beginning of regular expressions

- **Rule type:** `suggestion`
- 🔧 **Fixable** (`code`): Some problems reported by this rule are automatically fixable by the `--fix` [command line option](../use/command-line-interface#--fix)
- ❄️ **Frozen:** This rule is currently frozen and is not accepting feature requests.

Characters `/=` at the beginning of a regular expression literal can be confused with a division assignment operator.

```js
function bar() { return /=foo/; }
```

## Rule Details

This rule forbids equal signs (`=`) after the slash (`/`) at the beginning of a regular expression literal, because the characters `/=` can be confused with a division assignment operator.

Examples of **incorrect** code for this rule:

:::incorrect

```js
/*eslint no-div-regex: "error"*/

function bar() { return /=foo/; }
```

:::

Examples of **correct** code for this rule:

:::correct

```js
/*eslint no-div-regex: "error"*/

function bar() { return /[=]foo/; }
```

:::

## Options

This rule has no options.

## Related Rules

- [no-control-regex](no-control-regex)
- [no-regex-spaces](no-regex-spaces)

## Version

This rule was introduced in ESLint v0.1.0.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-div-regex.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-div-regex.js)
