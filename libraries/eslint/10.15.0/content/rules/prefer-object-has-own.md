---
title: prefer-object-has-own
rule_type: suggestion
further_reading:
- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwn
---

# prefer-object-has-own

Disallow use of `Object.prototype.hasOwnProperty.call()` and prefer use of `Object.hasOwn()`

- **Rule type:** `suggestion`
- 🔧 **Fixable** (`code`): Some problems reported by this rule are automatically fixable by the `--fix` [command line option](../use/command-line-interface#--fix)

It is very common to write code like:

```js
if (Object.prototype.hasOwnProperty.call(object, "foo")) {
  console.log("has property foo");
}
```

This is a common practice because methods on `Object.prototype` can sometimes be unavailable or redefined (see the [no-prototype-builtins](no-prototype-builtins) rule).

Introduced in ES2022, `Object.hasOwn()` is a shorter alternative to `Object.prototype.hasOwnProperty.call()`:

```js
if (Object.hasOwn(object, "foo")) {
  console.log("has property foo")
}
```

## Rule Details

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint prefer-object-has-own: "error"*/

Object.prototype.hasOwnProperty.call(obj, "a");

Object.hasOwnProperty.call(obj, "a");

({}).hasOwnProperty.call(obj, "a");

const hasProperty = Object.prototype.hasOwnProperty.call(object, property);
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint prefer-object-has-own: "error"*/

Object.hasOwn(obj, "a");

const hasProperty = Object.hasOwn(object, property);
```

:::

## Options

This rule has no options.

## When Not To Use It

This rule should not be used unless ES2022 is supported in your codebase.

## Version

This rule was introduced in ESLint v8.5.0.

## Further Reading

- [Object.hasOwn() - JavaScript | MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwn) — The Object.hasOwn() static method returns true if the specified object has the indicated property as its own property. If the property is inherited, or does not exist, the method returns false.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/prefer-object-has-own.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/prefer-object-has-own.js)
