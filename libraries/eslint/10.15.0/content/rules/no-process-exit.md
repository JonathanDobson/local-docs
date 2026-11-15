---
title: no-process-exit
rule_type: suggestion
---

# no-process-exit

Disallow the use of `process.exit()`

- **Rule type:** `suggestion`

> **Important:** This rule was **deprecated** in ESLint v7.0.0. It will be removed in **v11.0.0**. Please use the [corresponding rule](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-process-exit.md) in [eslint-plugin-n](https://github.com/eslint-community/eslint-plugin-n). [Learn more](https://eslint.org/docs/latest/use/migrating-to-7.0.0#deprecate-node-rules)

The `process.exit()` method in Node.js is used to immediately stop the Node.js process and exit. This is a dangerous operation because it can occur in any method at any point in time, potentially stopping a Node.js application completely when an error occurs. For example:

```js
if (somethingBadHappened) {
    console.error("Something bad happened!");
    process.exit(1);
}
```

This code could appear in any module and will stop the entire application when `somethingBadHappened` is truthy. This doesn't give the application any chance to respond to the error. It's usually better to throw an error and allow the application to handle it appropriately:

```js
if (somethingBadHappened) {
    throw new Error("Something bad happened!");
}
```

By throwing an error in this way, other parts of the application have an opportunity to handle the error rather than stopping the application altogether. If the error bubbles all the way up to the process without being handled, then the process will exit and a non-zero exit code will returned, so the end result is the same.

If you are using `process.exit()` only for specifying the exit code, you can set [`process.exitCode`](https://nodejs.org/api/process.html#process_process_exitcode) (introduced in Node.js 0.11.8) instead.

## Rule Details

This rule aims to prevent the use of `process.exit()` in Node.js JavaScript. As such, it warns whenever `process.exit()` is found in code.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-process-exit: "error"*/

process.exit(1);
process.exit(0);
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-process-exit: "error"*/

Process.exit();
var exit = process.exit;
```

:::

## When Not To Use It

There may be a part of a Node.js application that is responsible for determining the correct exit code to return upon exiting. In that case, you should turn this rule off to allow proper handling of the exit code.

## Version

This rule was introduced in ESLint v0.4.0.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-process-exit.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-process-exit.js)
