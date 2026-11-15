---
title: no-process-env
rule_type: suggestion
further_reading:
- https://stackoverflow.com/questions/5869216/how-to-store-node-js-deployment-settings-configuration-files
- https://blog.benhall.me.uk/2012/02/storing-application-config-data-in/
---

# no-process-env

Disallow the use of `process.env`

- **Rule type:** `suggestion`

> **Important:** This rule was **deprecated** in ESLint v7.0.0. It will be removed in **v11.0.0**. Please use the [corresponding rule](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-process-env.md) in [eslint-plugin-n](https://github.com/eslint-community/eslint-plugin-n). [Learn more](https://eslint.org/docs/latest/use/migrating-to-7.0.0#deprecate-node-rules)

The `process.env` object in Node.js is used to store deployment/configuration parameters. Littering it through out a project could lead to maintenance issues as it's another kind of global dependency. As such, it could lead to merge conflicts in a multi-user setup and deployment issues in a multi-server setup. Instead, one of the best practices is to define all those parameters in a single configuration/settings file which could be accessed throughout the project.

## Rule Details

This rule is aimed at discouraging use of `process.env` to avoid global dependencies. As such, it will warn whenever `process.env` is used.

Examples of **incorrect** code for this rule:

::: incorrect

```js
/*eslint no-process-env: "error"*/

if(process.env.NODE_ENV === "development") {
    //...
}
```

:::

Examples of **correct** code for this rule:

::: correct

```js
/*eslint no-process-env: "error"*/

var config = require("./config");

if(config.env === "development") {
    //...
}
```

:::

## When Not To Use It

If you prefer to use `process.env` throughout your project to retrieve values from environment variables, then you can safely disable this rule.

## Version

This rule was introduced in ESLint v0.9.0.

## Further Reading

- [How to store Node.js deployment settings/configuration files?](https://stackoverflow.com/questions/5869216/how-to-store-node-js-deployment-settings-configuration-files) — I have been working on a few Node apps, and I’ve been looking for a good pattern of storing deployment-related settings. In the Django world (where I come from), the common practise would be to hav...
- [Storing Node.js application config data – Ben Hall’s Blog](https://blog.benhall.me.uk/2012/02/storing-application-config-data-in/)

## Resources

- [Rule source](https://github.com/eslint/eslint/blob/v10.15.0/lib/rules/no-process-env.js)
- [Tests source](https://github.com/eslint/eslint/blob/v10.15.0/tests/lib/rules/no-process-env.js)
