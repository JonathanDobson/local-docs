---
title: max-lines
rule_type: suggestion
related_rules:
- complexity
- max-depth
- max-lines-per-function
- max-nested-callbacks
- max-params
- max-statements
further_reading:
- https://web.archive.org/web/20160725154648/http://www.mind2b.com/component/content/article/24-software-module-size-and-file-size
---

# max-lines

Enforce a maximum number of lines per file

- **Rule type:** `suggestion`

Some people consider large files a code smell. Large files tend to do a lot of things and can make it hard following what's going. While there is not an objective maximum number of lines considered acceptable in a file, most people would agree it should not be in the thousands. Recommendations usually range from 100 to 500 lines.

## Rule Details

This rule enforces a maximum number of lines per file, in order to aid in maintainability and reduce complexity.

Please note that most editors show an additional empty line at the end if the file ends with a line break. This rule does not count that extra line.

## Options

This rule has a number or object option:

* `"max"` (default `300`) enforces a maximum number of lines in a file.

* `"skipBlankLines": true` ignore lines made up purely of whitespace.

* `"skipComments": true` ignore lines containing just comments.

### max

Examples of **incorrect** code for this rule with a max value of `3`:

::: incorrect

```js
/*eslint max-lines: ["error", 3]*/
let a,
    b,
    c;
```

:::

::: incorrect

```js
/*eslint max-lines: ["error", 3]*/

let a,
    b,c;
```

:::

::: incorrect

```js
/*eslint max-lines: ["error", 3]*/
// a comment
let a,
    b,c;
```

:::

Examples of **correct** code for this rule with a max value of `3`:

::: correct

```js
/*eslint max-lines: ["error", 3]*/
let a,
    b, c;
```

:::

::: correct

```js
/*eslint max-lines: ["error", 3]*/

let a, b, c;
```

:::

::: correct

```js
/*eslint max-lines: ["error", 3]*/
// a comment
let a, b, c;
```

:::

### skipBlankLines

Examples of **incorrect** code for this rule with the `{ "skipBlankLines": true }` option:

::: incorrect

```js
/*eslint max-lines: ["error", {"max": 3, "skipBlankLines": true}]*/

let a,
    b,
    c;
```

:::

Examples of **correct** code for this rule with the `{ "skipBlankLines": true }` option:

::: correct

```js
/*eslint max-lines: ["error", {"max": 3, "skipBlankLines": true}]*/

let a,
    b, c;
```

:::

### skipComments

Examples of **incorrect** code for this rule with the `{ "skipComments": true }` option:

::: incorrect

```js
/*eslint max-lines: ["error", {"max": 2, "skipComments": true}]*/
// a comment
let a,
    b,
    c;
```

:::

Examples of **correct** code for this rule with the `{ "skipComments": true }` option:

::: correct

```js
/*eslint max-lines: ["error", {"max": 2, "skipComments": true}]*/
// a comment
let a,
    b, c;
```

:::

## When Not To Use It

You can turn this rule off if you are not concerned with the number of lines in your files.

## Compatibility

* **JSCS**: [maximumNumberOfLines](https://jscs-dev.github.io/rule/maximumNumberOfLines)

## Related Rules

- [complexity](complexity)
- [max-depth](max-depth)
- [max-lines-per-function](max-lines-per-function)
- [max-nested-callbacks](max-nested-callbacks)
- [max-params](max-params)
- [max-statements](max-statements)

## Version

This rule was introduced in ESLint v2.12.0.

## Further Reading

- [Software Module size and file size](https://web.archive.org/web/20160725154648/http://www.mind2b.com/component/content/article/24-software-module-size-and-file-size)

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/max-lines.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/max-lines.js)
