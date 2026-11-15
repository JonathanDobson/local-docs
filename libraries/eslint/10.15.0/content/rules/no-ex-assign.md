---
title: no-ex-assign
rule_type: problem
further_reading:
- https://bocoup.com/blog/the-catch-with-try-catch
---

# no-ex-assign

Disallow reassigning exceptions in `catch` clauses

- **Rule type:** `problem`
- ✅ **Recommended:** Using the recommended config from @eslint/js in a [configuration file](../use/configure/configuration-files#use-predefined-configurations) enables this rule

If a `catch` clause in a `try` statement accidentally (or purposely) assigns another value to the exception parameter, it is impossible to refer to the error from that point on.
Since there is no `arguments` object to offer alternative access to this data, assignment of the parameter is absolutely destructive.

## Rule Details

This rule disallows reassigning exceptions in `catch` clauses.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-ex-assign: "error"*/

try {
    // code
} catch (e) {
    e = 10;
}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-ex-assign: "error"*/

try {
    // code
} catch (e) {
    const foo = 10;
}
```

:::

## Options

This rule has no options.

## Version

This rule was introduced in ESLint v0.0.9.

## Further Reading

- [The](https://bocoup.com/blog/the-catch-with-try-catch) — I’ve recently been working on an update to JavaScript Debug, which has me doing a lot of cross-browser testing, and I noticed a few “interesting quirks” with try…catch in Internet Explorer 6-8 that I couldn’t find documented anywhere.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-ex-assign.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-ex-assign.js)
