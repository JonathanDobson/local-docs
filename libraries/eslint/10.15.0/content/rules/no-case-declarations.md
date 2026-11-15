---
title: no-case-declarations
rule_type: suggestion
related_rules:
- no-fallthrough
---

# no-case-declarations

Disallow lexical declarations in case clauses

- **Rule type:** `suggestion`
- ✅ **Recommended:** Using the recommended config from @eslint/js in a [configuration file](../use/configure/configuration-files#use-predefined-configurations) enables this rule
- 💡 **hasSuggestions:** Some problems reported by this rule are manually fixable by editor [suggestions](../use/core-concepts#rule-suggestions)

This rule disallows lexical declarations (`let`, `const`, `function` and `class`)
in `case`/`default` clauses. The reason is that the lexical declaration is visible
in the entire `switch` block but it only gets initialized when it is assigned, which
will only happen if the `case` where it is defined is reached.

To ensure that the lexical declaration only applies to the current `case` clause
wrap your clauses in blocks.

## Rule Details

This rule aims to prevent access to uninitialized lexical bindings as well as accessing hoisted functions across `case` clauses.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-case-declarations: "error"*/

switch (foo) {
    case 1:
        let x = 1;
        break;
    case 2:
        const y = 2;
        break;
    case 3:
        function f() {}
        break;
    default:
        class C {}
}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-case-declarations: "error"*/

// Declarations outside switch-statements are valid
const a = 0;

switch (foo) {
    // The following case clauses are wrapped into blocks using brackets
    case 1: {
        let x = 1;
        break;
    }
    case 2: {
        const y = 2;
        break;
    }
    case 3: {
        function f() {}
        break;
    }
    case 4:
        // Declarations using var without brackets are valid due to function-scope hoisting
        var z = 4;
        break;
    default: {
        class C {}
    }
}
```

:::

## Options

This rule has no options.

## When Not To Use It

If you depend on fall through behavior and want access to bindings introduced in the `case` block.

## Related Rules

- [no-fallthrough](no-fallthrough)

## Version

This rule was introduced in ESLint v1.9.0.

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-case-declarations.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-case-declarations.js)
