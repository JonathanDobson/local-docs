---
title: no-negated-in-lhs
rule_type: problem
---

# no-negated-in-lhs

Disallow negating the left operand in `in` expressions

- **Rule type:** `problem`

> **Important:** This rule was **deprecated** in ESLint v3.3.0. It will be removed in **v11.0.0**. Please replace the rule with [no-unsafe-negation](no-unsafe-negation). [Learn more](https://eslint.org/blog/2016/08/eslint-v3.3.0-released/#deprecated-rules)

Just as developers might type `-a + b` when they mean `-(a + b)` for the negative of a sum, they might type `!key in object` by mistake when they almost certainly mean `!(key in object)` to test that a key is not in an object.

## Rule Details

This rule disallows negating the left operand in `in` expressions.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-negated-in-lhs: "error"*/

if(!key in object) {
    // operator precedence makes it equivalent to (!key) in object
    // and type conversion makes it equivalent to (key ? "false" : "true") in object
}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-negated-in-lhs: "error"*/

if(!(key in object)) {
    // key is not in object
}

if(('' + !key) in object) {
    // make operator precedence and type conversion explicit
    // in a rare situation when that is the intended meaning
}
```

:::

## When Not To Use It

Never.

## Version

This rule was introduced in ESLint v0.1.2.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-negated-in-lhs.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-negated-in-lhs.js)
