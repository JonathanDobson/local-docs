---
title: no-buffer-constructor
rule_type: problem
further_reading:
- https://nodejs.org/api/buffer.html
- https://github.com/ChALkeR/notes/blob/master/Lets-fix-Buffer-API.md
- https://github.com/nodejs/node/issues/4660
---

# no-buffer-constructor

Disallow use of the `Buffer()` constructor

- **Rule type:** `problem`

> **Important:** This rule was **deprecated** in ESLint v7.0.0. It will be removed in **v11.0.0**. Please use the [corresponding rule](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-deprecated-api.md) in [eslint-plugin-n](https://github.com/eslint-community/eslint-plugin-n). [Learn more](https://eslint.org/docs/latest/use/migrating-to-7.0.0#deprecate-node-rules)

In Node.js, the behavior of the `Buffer` constructor is different depending on the type of its argument. Passing an argument from user input to `Buffer()` without validating its type can lead to security vulnerabilities such as remote memory disclosure and denial of service. As a result, the `Buffer` constructor has been deprecated and should not be used. Use the producer methods `Buffer.from`, `Buffer.alloc`, and `Buffer.allocUnsafe` instead.

## Rule Details

This rule disallows calling and constructing the `Buffer()` constructor.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/* eslint no-buffer-constructor: error */

new Buffer(5);
new Buffer([1, 2, 3]);

Buffer(5);
Buffer([1, 2, 3]);

new Buffer(res.body.amount);
new Buffer(res.body.values);
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/* eslint no-buffer-constructor: error */

Buffer.alloc(5);
Buffer.allocUnsafe(5);
Buffer.from([1, 2, 3]);

Buffer.alloc(res.body.amount);
Buffer.from(res.body.values);
```

:::

## When Not To Use It

If you don't use Node.js, or you still need to support versions of Node.js that lack methods like `Buffer.from`, then you should not enable this rule.

## Version

This rule was introduced in ESLint v4.0.0-alpha.0.

## Further Reading

- [Buffer | Node.js v18.2.0 Documentation](https://nodejs.org/api/buffer.html)
- [notes/Lets-fix-Buffer-API.md at master · ChALkeR/notes](https://github.com/ChALkeR/notes/blob/master/Lets-fix-Buffer-API.md) — Some public notes. Contribute to ChALkeR/notes development by creating an account on GitHub.
- [Buffer(number) is unsafe · Issue #4660 · nodejs/node](https://github.com/nodejs/node/issues/4660) — tl;dr This issue proposes: Change new Buffer(number) to return safe, zeroed-out memory Create a new API for creating uninitialized Buffers, Buffer.alloc(number) Update: Jan 15, 2016 Upon further co...

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-buffer-constructor.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-buffer-constructor.js)
