---
title: dot-location
rule_type: layout
related_rules:
- newline-after-var
- dot-notation
---

# dot-location

Enforce consistent newlines before and after dots

- **Rule type:** `layout`
- 🔧 **Fixable** (`code`): Some problems reported by this rule are automatically fixable by the `--fix` [command line option](../use/command-line-interface#--fix)

> **Important:** This rule was **deprecated** in ESLint v8.53.0. It will be removed in **v11.0.0**. Please use the [corresponding rule](https://eslint.style/rules/dot-location) in [@stylistic/eslint-plugin](https://eslint.style). [Learn more](https://eslint.org/blog/2023/10/deprecating-formatting-rules/)

JavaScript allows you to place newlines before or after a dot in a member expression.

Consistency in placing a newline before or after the dot can greatly increase readability.

```js
var a = universe.
        galaxy;

var b = universe
       .galaxy;
```

## Rule Details

This rule aims to enforce newline consistency in member expressions. This rule prevents the use of mixed newlines around the dot in a member expression.

## Options

The rule takes one option, a string:

* If it is `"object"` (default), the dot in a member expression should be on the same line as the object portion.
* If it is `"property"`, the dot in a member expression should be on the same line as the property portion.

### object

The default `"object"` option requires the dot to be on the same line as the object.

Examples of **incorrect** code for the default `"object"` option:

::: incorrect

```js
/*eslint dot-location: ["error", "object"]*/

var foo = object
.property;
```

:::

Examples of **correct** code for the default `"object"` option:

::: correct

```js
/*eslint dot-location: ["error", "object"]*/

var foo = object.
property;

var bar = (
    object
).
property;

var baz = object.property;
```

:::

### property

The `"property"` option requires the dot to be on the same line as the property.

Examples of **incorrect** code for the `"property"` option:

::: incorrect

```js
/*eslint dot-location: ["error", "property"]*/

var foo = object.
property;
```

:::

Examples of **correct** code for the `"property"` option:

::: correct

```js
/*eslint dot-location: ["error", "property"]*/

var foo = object
.property;
var bar = object.property;
```

:::

## When Not To Use It

You can turn this rule off if you are not concerned with the consistency of newlines before or after dots in member expressions.

## Related Rules

- [newline-after-var](newline-after-var)
- [dot-notation](dot-notation)

## Version

This rule was introduced in ESLint v0.21.0.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/dot-location.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/dot-location.js)
