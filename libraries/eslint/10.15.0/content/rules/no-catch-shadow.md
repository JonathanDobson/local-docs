---
title: no-catch-shadow
rule_type: suggestion
---

# no-catch-shadow

Disallow `catch` clause parameters from shadowing variables in the outer scope

- **Rule type:** `suggestion`

> **Important:** This rule was **deprecated** in ESLint v5.1.0. It will be removed in **v11.0.0**. Please replace the rule with [no-shadow](no-shadow). [Learn more](https://eslint.org/blog/2018/07/eslint-v5.1.0-released/)

In IE 8 and earlier, the catch clause parameter can overwrite the value of a variable in the outer scope, if that variable has the same name as the catch clause parameter.

```js
var err = "x";

try {
    throw "problem";
} catch (err) {

}

console.log(err)    // err is 'problem', not 'x'
```

## Rule Details

This rule is aimed at preventing unexpected behavior in your program that may arise from a bug in IE 8 and earlier, in which the catch clause parameter can leak into outer scopes. This rule will warn whenever it encounters a catch clause parameter that has the same name as a variable in an outer scope.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-catch-shadow: "error"*/

var err = "x";

try {
    throw "problem";
} catch (err) {

}

function error() {
    // ...
};

try {
    throw "problem";
} catch (error) {

}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-catch-shadow: "error"*/

var err = "x";

try {
    throw "problem";
} catch (e) {

}

function error() {
    // ...
};

try {
    throw "problem";
} catch (e) {

}
```

:::

## When Not To Use It

If you do not need to support IE 8 and earlier, you should turn this rule off.

## Version

This rule was introduced in ESLint v0.0.9.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-catch-shadow.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-catch-shadow.js)
