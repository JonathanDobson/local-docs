---
title: no-empty-static-block
layout: doc
rule_type: suggestion
related_rules:
- no-empty
- no-empty-function
further_reading:
- https://github.com/tc39/proposal-class-static-block
---

# no-empty-static-block

Disallow empty static blocks

- **Rule type:** `suggestion`
- ✅ **Recommended:** Using the recommended config from @eslint/js in a [configuration file](../use/configure/configuration-files#use-predefined-configurations) enables this rule
- 💡 **hasSuggestions:** Some problems reported by this rule are manually fixable by editor [suggestions](../use/core-concepts#rule-suggestions)

Empty static blocks, while not technically errors, usually occur due to refactoring that wasn't completed. They can cause confusion when reading code.

## Rule Details

This rule disallows empty static blocks. This rule ignores static blocks which contain a comment.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-empty-static-block: "error"*/

class Foo {
    static {}
}
```

:::

Examples of **correct** code for this rule:

:::correct

```js
/*eslint no-empty-static-block: "error"*/

class Foo {
    static {
        bar();
    }
}

class Bar {
    static {
        // comment
    }
}
```

:::

## Options

This rule has no options.

## When Not To Use It

This rule should not be used in environments prior to ES2022.

## Related Rules

- [no-empty](no-empty)
- [no-empty-function](no-empty-function)

## Version

This rule was introduced in ESLint v8.27.0.

## Further Reading

- [GitHub - tc39/proposal-class-static-block: ECMAScript class static initialization blocks](https://github.com/tc39/proposal-class-static-block) — ECMAScript class static initialization blocks. Contribute to tc39/proposal-class-static-block development by creating an account on GitHub.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-empty-static-block.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-empty-static-block.js)
