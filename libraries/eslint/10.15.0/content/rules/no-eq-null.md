---
title: no-eq-null
rule_type: suggestion
related_rules:
- eqeqeq
---

# no-eq-null

Disallow `null` comparisons without type-checking operators

- **Rule type:** `suggestion`

Comparing to `null` without a type-checking operator (`==` or `!=`) can have unintended results as the comparison will evaluate to `true` when comparing not just to `null`, but also to `undefined`.

```js
if (foo == null) {
  bar();
}
```

## Rule Details

The `no-eq-null` rule aims to reduce potential bugs and unwanted behavior by ensuring that comparisons to `null` only match `null`, and not also `undefined`. As such, it will flag comparisons to `null` when using `==` and `!=`.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-eq-null: "error"*/

if (foo == null) {
  bar();
}

while (qux != null) {
  baz();
}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-eq-null: "error"*/

if (foo === null) {
  bar();
}

while (qux !== null) {
  baz();
}
```

:::

## Options

This rule has no options.

## When Not To Use It

If you want to enforce type-checking operations in general, use the more powerful [eqeqeq](./eqeqeq) instead.

## Compatibility

* **JSHint**: This rule corresponds to `eqnull` rule of JSHint.

## Related Rules

- [eqeqeq](eqeqeq)

## Version

This rule was introduced in ESLint v0.0.9.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-eq-null.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-eq-null.js)
