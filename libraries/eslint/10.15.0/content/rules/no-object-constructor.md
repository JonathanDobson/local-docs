---
title: no-object-constructor
rule_type: suggestion
related_rules:
- no-array-constructor
- no-new-wrappers
---

# no-object-constructor

Disallow calls to the `Object` constructor without an argument

- **Rule type:** `suggestion`
- 💡 **hasSuggestions:** Some problems reported by this rule are manually fixable by editor [suggestions](../use/core-concepts#rule-suggestions)

Use of the `Object` constructor to construct a new empty object is generally discouraged in favor of object literal notation because of conciseness and because the `Object` global may be redefined.
The exception is when the `Object` constructor is used to intentionally wrap a specified value which is passed as an argument.

## Rule Details

This rule disallows calling the `Object` constructor without an argument.

Examples of **incorrect** code for this rule:

:::incorrect

```js
/*eslint no-object-constructor: "error"*/

Object();

new Object();
```

:::

Examples of **correct** code for this rule:

:::correct

```js
/*eslint no-object-constructor: "error"*/

Object("foo");

const obj = { a: 1, b: 2 };

const isObject = value => value === Object(value);

const createObject = Object => new Object();
```

:::

## Options

This rule has no options.

## When Not To Use It

If you wish to allow the use of the `Object` constructor, you can safely turn this rule off.

## Related Rules

- [no-array-constructor](no-array-constructor)
- [no-new-wrappers](no-new-wrappers)

## Version

This rule was introduced in ESLint v8.50.0.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-object-constructor.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-object-constructor.js)
