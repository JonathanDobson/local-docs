---
title: no-nonoctal-decimal-escape
rule_type: suggestion
related_rules:
- no-octal-escape
further_reading:
- https://tc39.es/ecma262/#prod-annexB-NonOctalDecimalEscapeSequence
---

# no-nonoctal-decimal-escape

Disallow `\8` and `\9` escape sequences in string literals

- **Rule type:** `suggestion`
- ✅ **Recommended:** Using the recommended config from @eslint/js in a [configuration file](../use/configure/configuration-files#use-predefined-configurations) enables this rule
- 💡 **hasSuggestions:** Some problems reported by this rule are manually fixable by editor [suggestions](../use/core-concepts#rule-suggestions)

Although not being specified in the language until ECMAScript 2021, `\8` and `\9` escape sequences in string literals were allowed in most JavaScript engines, and treated as "useless" escapes:

```js
"\8" === "8"; // true
"\9" === "9"; // true
```

Since ECMAScript 2021, these escape sequences are specified as [non-octal decimal escape sequences](https://tc39.es/ecma262/#prod-annexB-NonOctalDecimalEscapeSequence), retaining the same behavior.

Nevertheless, the ECMAScript specification treats `\8` and `\9` in string literals as a legacy feature. This syntax is optional if the ECMAScript host is not a web browser. Browsers still have to support it, but only in non-strict mode.

Regardless of your targeted environment, these escape sequences shouldn't be used when writing new code.

## Rule Details

This rule disallows `\8` and `\9` escape sequences in string literals.

Examples of **incorrect** code for this rule:

::: incorrect { "sourceType": "script" }

```js
/*eslint no-nonoctal-decimal-escape: "error"*/

"\8";

"\9";

const foo = "w\8less";

const bar = "December 1\9";

const baz = "Don't use \8 and \9 escapes.";

const quux = "\0\8";
```

:::

Examples of **correct** code for this rule:

::: correct { "sourceType": "script" }

```js
/*eslint no-nonoctal-decimal-escape: "error"*/

"8";

"9";

const foo = "w8less";

const bar = "December 19";

const baz = "Don't use \\8 and \\9 escapes.";

const quux = "\0\u0038";
```

:::

## Options

This rule has no options.

## Related Rules

- [no-octal-escape](no-octal-escape)

## Version

This rule was introduced in ESLint v7.14.0.

## Further Reading

- [ECMAScript® 2023 Language Specification](https://tc39.es/ecma262/#prod-annexB-NonOctalDecimalEscapeSequence)

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-nonoctal-decimal-escape.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-nonoctal-decimal-escape.js)
