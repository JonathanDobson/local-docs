---
title: no-label-var
rule_type: suggestion
related_rules:
- no-extra-label
- no-labels
- no-unused-labels
---

# no-label-var

Disallow labels that share a name with a variable

- **Rule type:** `suggestion`
- ❄️ **Frozen:** This rule is currently frozen and is not accepting feature requests.

## Rule Details

This rule aims to create clearer code by disallowing the bad practice of creating a label that shares a name with a variable that is in scope.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-label-var: "error"*/

var x = foo;
function bar() {
x:
  for (;;) {
    break x;
  }
}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-label-var: "error"*/

// The variable that has the same name as the label is not in scope.

function foo() {
  var q = t;
}

function bar() {
q:
  for(;;) {
    break q;
  }
}
```

:::

## Options

This rule has no options.

## When Not To Use It

If you don't want to be notified about usage of labels, then it's safe to disable this rule.

## Related Rules

- [no-extra-label](no-extra-label)
- [no-labels](no-labels)
- [no-unused-labels](no-unused-labels)

## Version

This rule was introduced in ESLint v0.0.9.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-label-var.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-label-var.js)
