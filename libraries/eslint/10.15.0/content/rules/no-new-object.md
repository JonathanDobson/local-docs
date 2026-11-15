---
title: no-new-object
rule_type: suggestion
related_rules:
- no-array-constructor
- no-new-wrappers
---

# no-new-object

Disallow `Object` constructors

- **Rule type:** `suggestion`

> **Important:** This rule was **deprecated** in ESLint v8.50.0. It will be removed in **v11.0.0**. Please replace the rule with [no-object-constructor](no-object-constructor). [Learn more](https://eslint.org/blog/2023/09/eslint-v8.50.0-released/)

The `Object` constructor is used to create new generic objects in JavaScript, such as:

```js
var myObject = new Object();
```

However, this is no different from using the more concise object literal syntax:

```js
var myObject = {};
```

For this reason, many prefer to always use the object literal syntax and never use the `Object` constructor.

While there are no performance differences between the two approaches, the byte savings and conciseness of the object literal form is what has made it the de facto way of creating new objects.

## Rule Details

This rule disallows calling the `Object` constructor with `new`.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-new-object: "error"*/

var myObject = new Object();

new Object();

var foo = new Object("foo");
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-new-object: "error"*/

var myObject = new CustomObject();

var myObject = {};

var Object = function Object() {};
new Object();

var foo = Object("foo");
```

:::

## When Not To Use It

If you wish to allow the use of the `Object` constructor with `new`, you can safely turn this rule off.

## Related Rules

- [no-array-constructor](no-array-constructor)
- [no-new-wrappers](no-new-wrappers)

## Version

This rule was introduced in ESLint v0.0.9.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-new-object.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-new-object.js)
