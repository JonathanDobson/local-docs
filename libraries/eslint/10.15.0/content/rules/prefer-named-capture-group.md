---
title: prefer-named-capture-group
rule_type: suggestion
related_rules:
- no-invalid-regexp
---

# prefer-named-capture-group

Enforce using named capture group in regular expression

- **Rule type:** `suggestion`
- 💡 **hasSuggestions:** Some problems reported by this rule are manually fixable by editor [suggestions](../use/core-concepts#rule-suggestions)

## Rule Details

With the landing of ECMAScript 2018, named capture groups can be used in regular expressions, which can improve their readability.
This rule is aimed at using named capture groups instead of numbered capture groups in regular expressions:

```js
const regex = /(?<year>[0-9]{4})/;
```

Alternatively, if your intention is not to _capture_ the results, but only express the alternative, use a non-capturing group:

```js
const regex = /(?:cauli|sun)flower/;
```

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint prefer-named-capture-group: "error"*/

const foo = /(ba[rz])/;
const bar = new RegExp('(ba[rz])');
const baz = RegExp('(ba[rz])');

foo.exec('bar')[1]; // Retrieve the group result.
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint prefer-named-capture-group: "error"*/

const foo = /(?<id>ba[rz])/;
const bar = new RegExp('(?<id>ba[rz])');
const baz = RegExp('(?<id>ba[rz])');
const xyz = /xyz(?:zy|abc)/;

foo.exec('bar').groups.id; // Retrieve the group result.
```

:::

## Options

This rule has no options.

## When Not To Use It

If you are targeting ECMAScript 2017 and/or older environments, you should not use this rule, because this ECMAScript feature is only supported in ECMAScript 2018 and/or newer environments.

## Related Rules

- [no-invalid-regexp](no-invalid-regexp)

## Version

This rule was introduced in ESLint v5.15.0.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/prefer-named-capture-group.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/prefer-named-capture-group.js)
