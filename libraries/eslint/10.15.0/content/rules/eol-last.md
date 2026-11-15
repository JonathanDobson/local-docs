---
title: eol-last
rule_type: layout
---

# eol-last

Require or disallow newline at the end of files

- **Rule type:** `layout`
- 🔧 **Fixable** (`whitespace`): Some problems reported by this rule are automatically fixable by the `--fix` [command line option](../use/command-line-interface#--fix)

> **Important:** This rule was **deprecated** in ESLint v8.53.0. It will be removed in **v11.0.0**. Please use the [corresponding rule](https://eslint.style/rules/eol-last) in [@stylistic/eslint-plugin](https://eslint.style). [Learn more](https://eslint.org/blog/2023/10/deprecating-formatting-rules/)

Trailing newlines in non-empty files are a common UNIX idiom. Benefits of
trailing newlines include the ability to concatenate or append to files as well
as output files to the terminal without interfering with shell prompts.

## Rule Details

This rule enforces at least one newline (or absence thereof) at the end
of non-empty files.

Prior to v0.16.0 this rule also enforced that there was only a single line at
the end of the file. If you still want this behavior, consider enabling
[no-multiple-empty-lines](no-multiple-empty-lines) with `maxEOF` and/or
[no-trailing-spaces](no-trailing-spaces).

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint eol-last: ["error", "always"]*/

function doSomething() {
  var foo = 2;
}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint eol-last: ["error", "always"]*/

function doSomething() {
  var foo = 2;
}

```

:::

## Options

This rule has a string option:

* `"always"` (default) enforces that files end with a newline (LF)
* `"never"` enforces that files do not end with a newline
* `"unix"` (deprecated) is identical to "always"
* `"windows"` (deprecated) is identical to "always", but will use a CRLF character when autofixing

**Deprecated:** The options `"unix"` and `"windows"` are deprecated. If you need to enforce a specific linebreak style, use this rule in conjunction with `linebreak-style`.

## Version

This rule was introduced in ESLint v0.7.1.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/eol-last.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/eol-last.js)
