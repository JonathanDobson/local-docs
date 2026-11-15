---
title: new-parens
rule_type: layout
---

# new-parens

Enforce or disallow parentheses when invoking a constructor with no arguments

- **Rule type:** `layout`
- 🔧 **Fixable** (`code`): Some problems reported by this rule are automatically fixable by the `--fix` [command line option](../use/command-line-interface#--fix)

> **Important:** This rule was **deprecated** in ESLint v8.53.0. It will be removed in **v11.0.0**. Please use the [corresponding rule](https://eslint.style/rules/new-parens) in [@stylistic/eslint-plugin](https://eslint.style). [Learn more](https://eslint.org/blog/2023/10/deprecating-formatting-rules/)

JavaScript allows the omission of parentheses when invoking a function via the `new` keyword and the constructor has no arguments. However, some coders believe that omitting the parentheses is inconsistent with the rest of the language and thus makes code less clear.

```js
var person = new Person;
```

## Rule Details

This rule can enforce or disallow parentheses when invoking a constructor with no arguments using the `new` keyword.

## Options

This rule takes one option.

* `"always"` enforces parenthesis after a new constructor with no arguments (default)
* `"never"` enforces no parenthesis after a new constructor with no arguments

### always

Examples of **incorrect** code for this rule with the `"always"` option:

::: incorrect

```js
/*eslint new-parens: "error"*/

var person = new Person;
var person = new (Person);
```

:::

Examples of **correct** code for this rule with the `"always"` option:

::: correct

```js
/*eslint new-parens: "error"*/

var person = new Person();
var person = new (Person)();
```

:::

### never

Examples of **incorrect** code for this rule with the `"never"` option:

::: incorrect

```js
/*eslint new-parens: ["error", "never"]*/

var person = new Person();
var person = new (Person)();
```

:::

Examples of **correct** code for this rule with the `"never"` option:

::: correct

```js
/*eslint new-parens: ["error", "never"]*/

var person = new Person;
var person = (new Person);
var person = new Person("Name");
```

:::

## Version

This rule was introduced in ESLint v0.0.6.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/new-parens.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/new-parens.js)
