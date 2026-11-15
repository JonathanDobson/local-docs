---
title: no-multi-str
rule_type: suggestion
---

# no-multi-str

Disallow multiline strings

- **Rule type:** `suggestion`
- ❄️ **Frozen:** This rule is currently frozen and is not accepting feature requests.

It's possible to create multiline strings in JavaScript by using a slash before a newline, such as:

```js
const x = "Line 1 \
         Line 2";
```

Some consider this to be a bad practice as it was an undocumented feature of JavaScript that was only formalized later.

## Rule Details

This rule is aimed at preventing the use of multiline strings.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-multi-str: "error"*/

const x = "some very \
long text";
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-multi-str: "error"*/

const x = "some very long text";

const y = "some very " +
        "long text";
```

:::

## Options

This rule has no options.

## Version

This rule was introduced in ESLint v0.0.9.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-multi-str.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-multi-str.js)
