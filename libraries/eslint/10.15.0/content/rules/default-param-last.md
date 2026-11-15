---
title: default-param-last
rule_type: suggestion
---

# default-param-last

Enforce default parameters to be last

- **Rule type:** `suggestion`
- ❄️ **Frozen:** This rule is currently frozen and is not accepting feature requests.
- **Dialects:** JavaScript, TypeScript

Putting default parameter at last allows function calls to omit optional tail arguments.

```js
// Correct: optional argument can be omitted
function createUser(id, isAdmin = false) {}
createUser("tabby")

// Incorrect: optional argument can **not** be omitted
function createUser(isAdmin = false, id) {}
createUser(undefined, "tabby")
```

## Rule Details

This rule enforces default parameters to be the last of parameters.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/* eslint default-param-last: ["error"] */

function f(a = 0, b) {}

function g(a, b = 0, c) {}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/* eslint default-param-last: ["error"] */

function f(a, b = 0) {}

function g(a, b = 0, c = 0) {}
```

:::

This rule additionally supports TypeScript type syntax.

Examples of **incorrect** TypeScript code for this rule:

::: incorrect

```ts
/* eslint default-param-last: ["error"] */

function h(a = 0, b: number) {}
```

:::

Examples of **correct** TypeScript code for this rule:

::: correct

```ts
/* eslint default-param-last: ["error"] */

function h(a = 0, b?: number) {}
```

:::

## Options

This rule has no options.

## Version

This rule was introduced in ESLint v6.4.0.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/default-param-last.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/default-param-last.js)
