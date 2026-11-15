---
title: Rules Reference
---

# Rules Reference

Rules in ESLint are grouped by type to help you understand their purpose. Each rule has emojis denoting:

- ✅ Recommended: if the recommended config from @eslint/js in a configuration file enables the rule.
- 🔧 Fixable: if some problems reported by the rule are automatically fixable by the `--fix` command line option
- 💡 hasSuggestions: if some problems reported by the rule are manually fixable by editor suggestions
- ❄️ Frozen: if the rule is currently frozen and not accepting feature requests.

## Possible Problems

These rules relate to possible logic errors in code:

| Rule | Description | |
|---|---|---|
| [array-callback-return](array-callback-return) | Enforce `return` statements in callbacks of array methods | 💡 |
| [constructor-super](constructor-super) | Require `super()` calls in constructors | ✅ |
| [for-direction](for-direction) | Enforce `for` loop update clause moving the counter in the right direction | ✅ |
| [getter-return](getter-return) | Enforce `return` statements in getters | ✅ |
| [no-async-promise-executor](no-async-promise-executor) | Disallow using an async function as a Promise executor | ✅ |
| [no-await-in-loop](no-await-in-loop) | Disallow `await` inside of loops |  |
| [no-class-assign](no-class-assign) | Disallow reassigning class members | ✅ |
| [no-compare-neg-zero](no-compare-neg-zero) | Disallow comparing against `-0` | ✅💡 |
| [no-cond-assign](no-cond-assign) | Disallow assignment operators in conditional expressions | ✅ |
| [no-const-assign](no-const-assign) | Disallow reassigning `const`, `using`, and `await using` variables | ✅ |
| [no-constant-binary-expression](no-constant-binary-expression) | Disallow expressions where the operation doesn't affect the value | ✅ |
| [no-constant-condition](no-constant-condition) | Disallow constant expressions in conditions | ✅ |
| [no-constructor-return](no-constructor-return) | Disallow returning value from constructor |  |
| [no-control-regex](no-control-regex) | Disallow control characters in regular expressions | ✅ |
| [no-debugger](no-debugger) | Disallow the use of `debugger` | ✅ |
| [no-dupe-args](no-dupe-args) | Disallow duplicate arguments in `function` definitions | ✅ |
| [no-dupe-class-members](no-dupe-class-members) | Disallow duplicate class members | ✅ |
| [no-dupe-else-if](no-dupe-else-if) | Disallow duplicate conditions in if-else-if chains | ✅ |
| [no-dupe-keys](no-dupe-keys) | Disallow duplicate keys in object literals | ✅ |
| [no-duplicate-case](no-duplicate-case) | Disallow duplicate case labels | ✅ |
| [no-duplicate-imports](no-duplicate-imports) | Disallow duplicate module imports |  |
| [no-empty-character-class](no-empty-character-class) | Disallow empty character classes in regular expressions | ✅ |
| [no-empty-pattern](no-empty-pattern) | Disallow empty destructuring patterns | ✅ |
| [no-ex-assign](no-ex-assign) | Disallow reassigning exceptions in `catch` clauses | ✅ |
| [no-fallthrough](no-fallthrough) | Disallow fallthrough of `case` statements | ✅ |
| [no-func-assign](no-func-assign) | Disallow reassigning `function` declarations | ✅ |
| [no-import-assign](no-import-assign) | Disallow assigning to imported bindings | ✅ |
| [no-inner-declarations](no-inner-declarations) | Disallow variable or `function` declarations in nested blocks |  |
| [no-invalid-regexp](no-invalid-regexp) | Disallow invalid regular expression strings in `RegExp` constructors | ✅ |
| [no-irregular-whitespace](no-irregular-whitespace) | Disallow irregular whitespace | ✅ |
| [no-loss-of-precision](no-loss-of-precision) | Disallow literal numbers that lose precision | ✅ |
| [no-misleading-character-class](no-misleading-character-class) | Disallow characters which are made with multiple code points in character class syntax | ✅💡 |
| [no-new-native-nonconstructor](no-new-native-nonconstructor) | Disallow `new` operators with global non-constructor functions | ✅ |
| [no-obj-calls](no-obj-calls) | Disallow calling global object properties as functions | ✅ |
| [no-promise-executor-return](no-promise-executor-return) | Disallow returning values from Promise executor functions | 💡 |
| [no-prototype-builtins](no-prototype-builtins) | Disallow calling some `Object.prototype` methods directly on objects | ✅💡 |
| [no-self-assign](no-self-assign) | Disallow assignments where both sides are exactly the same | ✅ |
| [no-self-compare](no-self-compare) | Disallow comparisons where both sides are exactly the same |  |
| [no-setter-return](no-setter-return) | Disallow returning values from setters | ✅ |
| [no-sparse-arrays](no-sparse-arrays) | Disallow sparse arrays | ✅ |
| [no-template-curly-in-string](no-template-curly-in-string) | Disallow template literal placeholder syntax in regular strings |  |
| [no-this-before-super](no-this-before-super) | Disallow `this`/`super` before calling `super()` in constructors | ✅ |
| [no-unassigned-vars](no-unassigned-vars) | Disallow `let` or `var` variables that are read but never assigned | ✅ |
| [no-undef](no-undef) | Disallow the use of undeclared variables unless mentioned in `/*global */` comments | ✅ |
| [no-unexpected-multiline](no-unexpected-multiline) | Disallow confusing multiline expressions | ✅ |
| [no-unmodified-loop-condition](no-unmodified-loop-condition) | Disallow unmodified loop conditions |  |
| [no-unreachable](no-unreachable) | Disallow unreachable code after `return`, `throw`, `continue`, and `break` statements | ✅ |
| [no-unreachable-loop](no-unreachable-loop) | Disallow loops with a body that allows only one iteration |  |
| [no-unsafe-finally](no-unsafe-finally) | Disallow control flow statements in `finally` blocks | ✅ |
| [no-unsafe-negation](no-unsafe-negation) | Disallow negating the left operand of relational operators | ✅💡 |
| [no-unsafe-optional-chaining](no-unsafe-optional-chaining) | Disallow use of optional chaining in contexts where the `undefined` value is not allowed | ✅ |
| [no-unused-private-class-members](no-unused-private-class-members) | Disallow unused private class members | ✅💡 |
| [no-unused-vars](no-unused-vars) | Disallow unused variables | ✅💡 |
| [no-use-before-define](no-use-before-define) | Disallow the use of variables before they are defined |  |
| [no-useless-assignment](no-useless-assignment) | Disallow variable assignments when the value is not used | ✅ |
| [no-useless-backreference](no-useless-backreference) | Disallow useless backreferences in regular expressions | ✅ |
| [require-atomic-updates](require-atomic-updates) | Disallow assignments that can lead to race conditions due to usage of `await` or `yield` |  |
| [use-isnan](use-isnan) | Require calls to `isNaN()` when checking for `NaN` | ✅💡 |
| [valid-typeof](valid-typeof) | Enforce comparing `typeof` expressions against valid strings | ✅💡 |

## Suggestions

These rules suggest alternate ways of doing things:

| Rule | Description | |
|---|---|---|
| [accessor-pairs](accessor-pairs) | Enforce getter and setter pairs in objects and classes |  |
| [arrow-body-style](arrow-body-style) | Require braces around arrow function bodies | 🔧❄️ |
| [block-scoped-var](block-scoped-var) | Enforce the use of variables within the scope they are defined |  |
| [camelcase](camelcase) | Enforce camelcase naming convention | ❄️ |
| [capitalized-comments](capitalized-comments) | Enforce or disallow capitalization of the first letter of a comment | 🔧❄️ |
| [class-methods-use-this](class-methods-use-this) | Enforce that class methods utilize `this` |  |
| [complexity](complexity) | Enforce a maximum cyclomatic complexity allowed in a program |  |
| [consistent-return](consistent-return) | Require `return` statements to either always or never specify values |  |
| [consistent-this](consistent-this) | Enforce consistent naming when capturing the current execution context | ❄️ |
| [curly](curly) | Enforce consistent brace style for all control statements | 🔧❄️ |
| [default-case](default-case) | Require `default` cases in `switch` statements |  |
| [default-case-last](default-case-last) | Enforce `default` clauses in `switch` statements to be last |  |
| [default-param-last](default-param-last) | Enforce default parameters to be last | ❄️ |
| [dot-notation](dot-notation) | Enforce dot notation whenever possible | 🔧❄️ |
| [eqeqeq](eqeqeq) | Require the use of `===` and `!==` | 🔧💡 |
| [func-name-matching](func-name-matching) | Require function names to match the name of the variable or property to which they are assigned | ❄️ |
| [func-names](func-names) | Require or disallow named `function` expressions |  |
| [func-style](func-style) | Enforce the consistent use of either `function` declarations or expressions assigned to variables | ❄️ |
| [grouped-accessor-pairs](grouped-accessor-pairs) | Require grouped accessor pairs in object literals and classes |  |
| [guard-for-in](guard-for-in) | Require `for-in` loops to include an `if` statement |  |
| [id-denylist](id-denylist) | Disallow specified identifiers | ❄️ |
| [id-length](id-length) | Enforce minimum and maximum identifier lengths | ❄️ |
| [id-match](id-match) | Require identifiers to match a specified regular expression | ❄️ |
| [init-declarations](init-declarations) | Require or disallow initialization in variable declarations | ❄️ |
| [logical-assignment-operators](logical-assignment-operators) | Require or disallow logical assignment operator shorthand | 🔧💡❄️ |
| [max-classes-per-file](max-classes-per-file) | Enforce a maximum number of classes per file |  |
| [max-depth](max-depth) | Enforce a maximum depth that blocks can be nested |  |
| [max-lines](max-lines) | Enforce a maximum number of lines per file |  |
| [max-lines-per-function](max-lines-per-function) | Enforce a maximum number of lines of code in a function |  |
| [max-nested-callbacks](max-nested-callbacks) | Enforce a maximum depth that callbacks can be nested |  |
| [max-params](max-params) | Enforce a maximum number of parameters in function definitions |  |
| [max-statements](max-statements) | Enforce a maximum number of statements allowed in function blocks |  |
| [new-cap](new-cap) | Require constructor names to begin with a capital letter |  |
| [no-alert](no-alert) | Disallow the use of `alert`, `confirm`, and `prompt` |  |
| [no-array-constructor](no-array-constructor) | Disallow `Array` constructors | 🔧💡 |
| [no-bitwise](no-bitwise) | Disallow bitwise operators |  |
| [no-caller](no-caller) | Disallow the use of `arguments.caller` or `arguments.callee` |  |
| [no-case-declarations](no-case-declarations) | Disallow lexical declarations in case clauses | ✅💡 |
| [no-console](no-console) | Disallow the use of `console` | 💡 |
| [no-continue](no-continue) | Disallow `continue` statements | ❄️ |
| [no-delete-var](no-delete-var) | Disallow deleting variables | ✅ |
| [no-div-regex](no-div-regex) | Disallow equal signs explicitly at the beginning of regular expressions | 🔧❄️ |
| [no-else-return](no-else-return) | Disallow `else` blocks after `return` statements in `if` statements | 🔧❄️ |
| [no-empty](no-empty) | Disallow empty block statements | ✅💡 |
| [no-empty-function](no-empty-function) | Disallow empty functions | 💡 |
| [no-empty-static-block](no-empty-static-block) | Disallow empty static blocks | ✅💡 |
| [no-eq-null](no-eq-null) | Disallow `null` comparisons without type-checking operators |  |
| [no-eval](no-eval) | Disallow the use of `eval()` |  |
| [no-extend-native](no-extend-native) | Disallow extending native types |  |
| [no-extra-bind](no-extra-bind) | Disallow unnecessary calls to `.bind()` | 🔧 |
| [no-extra-boolean-cast](no-extra-boolean-cast) | Disallow unnecessary boolean casts | ✅🔧❄️ |
| [no-extra-label](no-extra-label) | Disallow unnecessary labels | 🔧❄️ |
| [no-global-assign](no-global-assign) | Disallow assignments to native objects or read-only global variables | ✅ |
| [no-implicit-coercion](no-implicit-coercion) | Disallow shorthand type conversions | 🔧💡❄️ |
| [no-implicit-globals](no-implicit-globals) | Disallow declarations in the global scope |  |
| [no-implied-eval](no-implied-eval) | Disallow the use of `eval()`-like methods |  |
| [no-inline-comments](no-inline-comments) | Disallow inline comments after code | ❄️ |
| [no-invalid-this](no-invalid-this) | Disallow use of `this` in contexts where the value of `this` is `undefined` |  |
| [no-iterator](no-iterator) | Disallow the use of the `__iterator__` property |  |
| [no-label-var](no-label-var) | Disallow labels that share a name with a variable | ❄️ |
| [no-labels](no-labels) | Disallow labeled statements | ❄️ |
| [no-lone-blocks](no-lone-blocks) | Disallow unnecessary nested blocks |  |
| [no-lonely-if](no-lonely-if) | Disallow `if` statements as the only statement in `else` blocks | 🔧❄️ |
| [no-loop-func](no-loop-func) | Disallow function declarations that contain unsafe references inside loop statements |  |
| [no-magic-numbers](no-magic-numbers) | Disallow magic numbers | ❄️ |
| [no-multi-assign](no-multi-assign) | Disallow use of chained assignment expressions |  |
| [no-multi-str](no-multi-str) | Disallow multiline strings | ❄️ |
| [no-negated-condition](no-negated-condition) | Disallow negated conditions | ❄️ |
| [no-nested-ternary](no-nested-ternary) | Disallow nested ternary expressions | ❄️ |
| [no-new](no-new) | Disallow `new` operators outside of assignments or comparisons |  |
| [no-new-func](no-new-func) | Disallow `new` operators with the `Function` object |  |
| [no-new-wrappers](no-new-wrappers) | Disallow `new` operators with the `String`, `Number`, and `Boolean` objects |  |
| [no-nonoctal-decimal-escape](no-nonoctal-decimal-escape) | Disallow `\8` and `\9` escape sequences in string literals | ✅💡 |
| [no-object-constructor](no-object-constructor) | Disallow calls to the `Object` constructor without an argument | 💡 |
| [no-octal](no-octal) | Disallow octal literals | ✅ |
| [no-octal-escape](no-octal-escape) | Disallow octal escape sequences in string literals |  |
| [no-param-reassign](no-param-reassign) | Disallow reassigning function parameters |  |
| [no-plusplus](no-plusplus) | Disallow the unary operators `++` and `--` | ❄️ |
| [no-proto](no-proto) | Disallow the use of the `__proto__` property |  |
| [no-redeclare](no-redeclare) | Disallow variable redeclaration | ✅ |
| [no-regex-spaces](no-regex-spaces) | Disallow multiple spaces in regular expressions | ✅🔧 |
| [no-restricted-exports](no-restricted-exports) | Disallow specified names in exports |  |
| [no-restricted-globals](no-restricted-globals) | Disallow specified global variables |  |
| [no-restricted-imports](no-restricted-imports) | Disallow specified modules when loaded by `import` |  |
| [no-restricted-properties](no-restricted-properties) | Disallow certain properties on certain objects |  |
| [no-restricted-syntax](no-restricted-syntax) | Disallow specified syntax |  |
| [no-return-assign](no-return-assign) | Disallow assignment operators in `return` statements |  |
| [no-script-url](no-script-url) | Disallow `javascript:` URLs |  |
| [no-sequences](no-sequences) | Disallow comma operators |  |
| [no-shadow](no-shadow) | Disallow variable declarations from shadowing variables declared in the outer scope |  |
| [no-shadow-restricted-names](no-shadow-restricted-names) | Disallow identifiers from shadowing restricted names | ✅ |
| [no-ternary](no-ternary) | Disallow ternary operators | ❄️ |
| [no-throw-literal](no-throw-literal) | Disallow throwing literals as exceptions |  |
| [no-undef-init](no-undef-init) | Disallow initializing variables to `undefined` | 🔧❄️ |
| [no-undefined](no-undefined) | Disallow the use of `undefined` as an identifier | ❄️ |
| [no-underscore-dangle](no-underscore-dangle) | Disallow dangling underscores in identifiers | ❄️ |
| [no-unneeded-ternary](no-unneeded-ternary) | Disallow ternary operators when simpler alternatives exist | 🔧❄️ |
| [no-unused-expressions](no-unused-expressions) | Disallow unused expressions |  |
| [no-unused-labels](no-unused-labels) | Disallow unused labels | ✅🔧 |
| [no-useless-call](no-useless-call) | Disallow unnecessary calls to `.call()` and `.apply()` |  |
| [no-useless-catch](no-useless-catch) | Disallow unnecessary `catch` clauses | ✅ |
| [no-useless-computed-key](no-useless-computed-key) | Disallow unnecessary computed property keys in objects and classes | 🔧❄️ |
| [no-useless-concat](no-useless-concat) | Disallow unnecessary concatenation of literals or template literals | ❄️ |
| [no-useless-constructor](no-useless-constructor) | Disallow unnecessary constructors | 💡 |
| [no-useless-escape](no-useless-escape) | Disallow unnecessary escape characters | ✅💡 |
| [no-useless-rename](no-useless-rename) | Disallow renaming import, export, and destructured assignments to the same name | 🔧 |
| [no-useless-return](no-useless-return) | Disallow redundant return statements | 🔧 |
| [no-var](no-var) | Require `let` or `const` instead of `var` | 🔧 |
| [no-void](no-void) | Disallow `void` operators | ❄️ |
| [no-warning-comments](no-warning-comments) | Disallow specified warning terms in comments | ❄️ |
| [no-with](no-with) | Disallow `with` statements | ✅ |
| [object-shorthand](object-shorthand) | Require or disallow method and property shorthand syntax for object literals | 🔧❄️ |
| [one-var](one-var) | Enforce variables to be declared either together or separately in functions | 🔧❄️ |
| [operator-assignment](operator-assignment) | Require or disallow assignment operator shorthand where possible | 🔧❄️ |
| [prefer-arrow-callback](prefer-arrow-callback) | Require using arrow functions for callbacks | 🔧❄️ |
| [prefer-const](prefer-const) | Require `const` declarations for variables that are never reassigned after declared | 🔧 |
| [prefer-destructuring](prefer-destructuring) | Require destructuring from arrays and/or objects | 🔧❄️ |
| [prefer-exponentiation-operator](prefer-exponentiation-operator) | Disallow the use of `Math.pow` in favor of the `**` operator | 🔧❄️ |
| [prefer-named-capture-group](prefer-named-capture-group) | Enforce using named capture group in regular expression | 💡 |
| [prefer-numeric-literals](prefer-numeric-literals) | Disallow `parseInt()` and `Number.parseInt()` in favor of binary, octal, and hexadecimal literals | 🔧❄️ |
| [prefer-object-has-own](prefer-object-has-own) | Disallow use of `Object.prototype.hasOwnProperty.call()` and prefer use of `Object.hasOwn()` | 🔧 |
| [prefer-object-spread](prefer-object-spread) | Disallow using `Object.assign` with an object literal as the first argument and prefer the use of object spread instead | 🔧❄️ |
| [prefer-promise-reject-errors](prefer-promise-reject-errors) | Require using Error objects as Promise rejection reasons |  |
| [prefer-regex-literals](prefer-regex-literals) | Disallow use of the `RegExp` constructor in favor of regular expression literals | 💡 |
| [prefer-rest-params](prefer-rest-params) | Require rest parameters instead of `arguments` |  |
| [prefer-spread](prefer-spread) | Require spread operators instead of `.apply()` | ❄️ |
| [prefer-template](prefer-template) | Require template literals instead of string concatenation | 🔧❄️ |
| [preserve-caught-error](preserve-caught-error) | Disallow losing originally caught error when re-throwing custom errors | ✅💡 |
| [radix](radix) | Enforce the use of the radix argument when using `parseInt()` | 💡 |
| [require-await](require-await) | Disallow async functions which have no `await` expression | 💡 |
| [require-unicode-regexp](require-unicode-regexp) | Enforce the use of `u` or `v` flag on regular expressions | 💡 |
| [require-yield](require-yield) | Require generator functions to contain `yield` | ✅ |
| [sort-imports](sort-imports) | Enforce sorted `import` declarations within modules | 🔧❄️ |
| [sort-keys](sort-keys) | Require object keys to be sorted | ❄️ |
| [sort-vars](sort-vars) | Require variables within the same declaration block to be sorted | 🔧❄️ |
| [strict](strict) | Require or disallow strict mode directives | 🔧 |
| [symbol-description](symbol-description) | Require symbol descriptions |  |
| [vars-on-top](vars-on-top) | Require `var` declarations be placed at the top of their containing scope | ❄️ |
| [yoda](yoda) | Require or disallow "Yoda" conditions | 🔧❄️ |

## Layout & Formatting

These rules care about how the code looks rather than how it executes:

| Rule | Description | |
|---|---|---|
| [unicode-bom](unicode-bom) | Require or disallow Unicode byte order mark (BOM) | 🔧 |

## Deprecated

These rules have been deprecated in accordance with the [deprecation policy](../use/rule-deprecation), and replaced by newer rules:

| Rule | Replaced by | |
|---|---|---|
| [array-bracket-newline](array-bracket-newline) | [array-bracket-newline](https://eslint.style/rules/array-bracket-newline) (@stylistic/eslint-plugin) | 🔧 |
| [array-bracket-spacing](array-bracket-spacing) | [array-bracket-spacing](https://eslint.style/rules/array-bracket-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [array-element-newline](array-element-newline) | [array-element-newline](https://eslint.style/rules/array-element-newline) (@stylistic/eslint-plugin) | 🔧 |
| [arrow-parens](arrow-parens) | [arrow-parens](https://eslint.style/rules/arrow-parens) (@stylistic/eslint-plugin) | 🔧 |
| [arrow-spacing](arrow-spacing) | [arrow-spacing](https://eslint.style/rules/arrow-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [block-spacing](block-spacing) | [block-spacing](https://eslint.style/rules/block-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [brace-style](brace-style) | [brace-style](https://eslint.style/rules/brace-style) (@stylistic/eslint-plugin) | 🔧 |
| [callback-return](callback-return) | [callback-return](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/callback-return.md) (eslint-plugin-n) |  |
| [comma-dangle](comma-dangle) | [comma-dangle](https://eslint.style/rules/comma-dangle) (@stylistic/eslint-plugin) | 🔧 |
| [comma-spacing](comma-spacing) | [comma-spacing](https://eslint.style/rules/comma-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [comma-style](comma-style) | [comma-style](https://eslint.style/rules/comma-style) (@stylistic/eslint-plugin) | 🔧 |
| [computed-property-spacing](computed-property-spacing) | [computed-property-spacing](https://eslint.style/rules/computed-property-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [dot-location](dot-location) | [dot-location](https://eslint.style/rules/dot-location) (@stylistic/eslint-plugin) | 🔧 |
| [eol-last](eol-last) | [eol-last](https://eslint.style/rules/eol-last) (@stylistic/eslint-plugin) | 🔧 |
| [func-call-spacing](func-call-spacing) | [function-call-spacing](https://eslint.style/rules/function-call-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [function-call-argument-newline](function-call-argument-newline) | [function-call-argument-newline](https://eslint.style/rules/function-call-argument-newline) (@stylistic/eslint-plugin) | 🔧 |
| [function-paren-newline](function-paren-newline) | [function-paren-newline](https://eslint.style/rules/function-paren-newline) (@stylistic/eslint-plugin) | 🔧 |
| [generator-star-spacing](generator-star-spacing) | [generator-star-spacing](https://eslint.style/rules/generator-star-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [global-require](global-require) | [global-require](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/global-require.md) (eslint-plugin-n) |  |
| [handle-callback-err](handle-callback-err) | [handle-callback-err](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/handle-callback-err.md) (eslint-plugin-n) |  |
| [id-blacklist](id-blacklist) | [id-denylist](https://eslint.org/docs/rules/id-denylist) |  |
| [implicit-arrow-linebreak](implicit-arrow-linebreak) | [implicit-arrow-linebreak](https://eslint.style/rules/implicit-arrow-linebreak) (@stylistic/eslint-plugin) | 🔧 |
| [indent](indent) | [indent](https://eslint.style/rules/indent) (@stylistic/eslint-plugin) | 🔧 |
| [indent-legacy](indent-legacy) | [indent](https://eslint.style/rules/indent) (@stylistic/eslint-plugin) | 🔧 |
| [jsx-quotes](jsx-quotes) | [jsx-quotes](https://eslint.style/rules/jsx-quotes) (@stylistic/eslint-plugin) | 🔧 |
| [key-spacing](key-spacing) | [key-spacing](https://eslint.style/rules/key-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [keyword-spacing](keyword-spacing) | [keyword-spacing](https://eslint.style/rules/keyword-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [line-comment-position](line-comment-position) | [line-comment-position](https://eslint.style/rules/line-comment-position) (@stylistic/eslint-plugin) |  |
| [linebreak-style](linebreak-style) | [linebreak-style](https://eslint.style/rules/linebreak-style) (@stylistic/eslint-plugin) | 🔧 |
| [lines-around-comment](lines-around-comment) | [lines-around-comment](https://eslint.style/rules/lines-around-comment) (@stylistic/eslint-plugin) | 🔧 |
| [lines-around-directive](lines-around-directive) | [padding-line-between-statements](https://eslint.style/rules/padding-line-between-statements) (@stylistic/eslint-plugin) | 🔧 |
| [lines-between-class-members](lines-between-class-members) | [lines-between-class-members](https://eslint.style/rules/lines-between-class-members) (@stylistic/eslint-plugin) | 🔧 |
| [max-len](max-len) | [max-len](https://eslint.style/rules/max-len) (@stylistic/eslint-plugin) |  |
| [max-statements-per-line](max-statements-per-line) | [max-statements-per-line](https://eslint.style/rules/max-statements-per-line) (@stylistic/eslint-plugin) |  |
| [multiline-comment-style](multiline-comment-style) | [multiline-comment-style](https://eslint.style/rules/multiline-comment-style) (@stylistic/eslint-plugin) | 🔧 |
| [multiline-ternary](multiline-ternary) | [multiline-ternary](https://eslint.style/rules/multiline-ternary) (@stylistic/eslint-plugin) | 🔧 |
| [new-parens](new-parens) | [new-parens](https://eslint.style/rules/new-parens) (@stylistic/eslint-plugin) | 🔧 |
| [newline-after-var](newline-after-var) | [padding-line-between-statements](https://eslint.style/rules/padding-line-between-statements) (@stylistic/eslint-plugin) | 🔧 |
| [newline-before-return](newline-before-return) | [padding-line-between-statements](https://eslint.style/rules/padding-line-between-statements) (@stylistic/eslint-plugin) | 🔧 |
| [newline-per-chained-call](newline-per-chained-call) | [newline-per-chained-call](https://eslint.style/rules/newline-per-chained-call) (@stylistic/eslint-plugin) | 🔧 |
| [no-buffer-constructor](no-buffer-constructor) | [no-deprecated-api](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-deprecated-api.md) (eslint-plugin-n) |  |
| [no-catch-shadow](no-catch-shadow) | [no-shadow](https://eslint.org/docs/rules/no-shadow) |  |
| [no-confusing-arrow](no-confusing-arrow) | [no-confusing-arrow](https://eslint.style/rules/no-confusing-arrow) (@stylistic/eslint-plugin) | 🔧 |
| [no-extra-parens](no-extra-parens) | [no-extra-parens](https://eslint.style/rules/no-extra-parens) (@stylistic/eslint-plugin) | 🔧 |
| [no-extra-semi](no-extra-semi) | [no-extra-semi](https://eslint.style/rules/no-extra-semi) (@stylistic/eslint-plugin) | 🔧 |
| [no-floating-decimal](no-floating-decimal) | [no-floating-decimal](https://eslint.style/rules/no-floating-decimal) (@stylistic/eslint-plugin) | 🔧 |
| [no-mixed-operators](no-mixed-operators) | [no-mixed-operators](https://eslint.style/rules/no-mixed-operators) (@stylistic/eslint-plugin) |  |
| [no-mixed-requires](no-mixed-requires) | [no-mixed-requires](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-mixed-requires.md) (eslint-plugin-n) |  |
| [no-mixed-spaces-and-tabs](no-mixed-spaces-and-tabs) | [no-mixed-spaces-and-tabs](https://eslint.style/rules/no-mixed-spaces-and-tabs) (@stylistic/eslint-plugin) |  |
| [no-multi-spaces](no-multi-spaces) | [no-multi-spaces](https://eslint.style/rules/no-multi-spaces) (@stylistic/eslint-plugin) | 🔧 |
| [no-multiple-empty-lines](no-multiple-empty-lines) | [no-multiple-empty-lines](https://eslint.style/rules/no-multiple-empty-lines) (@stylistic/eslint-plugin) | 🔧 |
| [no-native-reassign](no-native-reassign) | [no-global-assign](https://eslint.org/docs/rules/no-global-assign) |  |
| [no-negated-in-lhs](no-negated-in-lhs) | [no-unsafe-negation](https://eslint.org/docs/rules/no-unsafe-negation) |  |
| [no-new-object](no-new-object) | [no-object-constructor](https://eslint.org/docs/rules/no-object-constructor) |  |
| [no-new-require](no-new-require) | [no-new-require](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-new-require.md) (eslint-plugin-n) |  |
| [no-new-symbol](no-new-symbol) | [no-new-native-nonconstructor](https://eslint.org/docs/latest/rules/no-new-native-nonconstructor) |  |
| [no-path-concat](no-path-concat) | [no-path-concat](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-path-concat.md) (eslint-plugin-n) |  |
| [no-process-env](no-process-env) | [no-process-env](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-process-env.md) (eslint-plugin-n) |  |
| [no-process-exit](no-process-exit) | [no-process-exit](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-process-exit.md) (eslint-plugin-n) |  |
| [no-restricted-modules](no-restricted-modules) | [no-restricted-require](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-restricted-require.md) (eslint-plugin-n) |  |
| [no-return-await](no-return-await) | none | 💡 |
| [no-spaced-func](no-spaced-func) | [function-call-spacing](https://eslint.style/rules/function-call-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [no-sync](no-sync) | [no-sync](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules/no-sync.md) (eslint-plugin-n) |  |
| [no-tabs](no-tabs) | [no-tabs](https://eslint.style/rules/no-tabs) (@stylistic/eslint-plugin) |  |
| [no-trailing-spaces](no-trailing-spaces) | [no-trailing-spaces](https://eslint.style/rules/no-trailing-spaces) (@stylistic/eslint-plugin) | 🔧 |
| [no-whitespace-before-property](no-whitespace-before-property) | [no-whitespace-before-property](https://eslint.style/rules/no-whitespace-before-property) (@stylistic/eslint-plugin) | 🔧 |
| [nonblock-statement-body-position](nonblock-statement-body-position) | [nonblock-statement-body-position](https://eslint.style/rules/nonblock-statement-body-position) (@stylistic/eslint-plugin) | 🔧 |
| [object-curly-newline](object-curly-newline) | [object-curly-newline](https://eslint.style/rules/object-curly-newline) (@stylistic/eslint-plugin) | 🔧 |
| [object-curly-spacing](object-curly-spacing) | [object-curly-spacing](https://eslint.style/rules/object-curly-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [object-property-newline](object-property-newline) | [object-property-newline](https://eslint.style/rules/object-property-newline) (@stylistic/eslint-plugin) | 🔧 |
| [one-var-declaration-per-line](one-var-declaration-per-line) | [one-var-declaration-per-line](https://eslint.style/rules/one-var-declaration-per-line) (@stylistic/eslint-plugin) | 🔧 |
| [operator-linebreak](operator-linebreak) | [operator-linebreak](https://eslint.style/rules/operator-linebreak) (@stylistic/eslint-plugin) | 🔧 |
| [padded-blocks](padded-blocks) | [padded-blocks](https://eslint.style/rules/padded-blocks) (@stylistic/eslint-plugin) | 🔧 |
| [padding-line-between-statements](padding-line-between-statements) | [padding-line-between-statements](https://eslint.style/rules/padding-line-between-statements) (@stylistic/eslint-plugin) | 🔧 |
| [prefer-reflect](prefer-reflect) | none |  |
| [quote-props](quote-props) | [quote-props](https://eslint.style/rules/quote-props) (@stylistic/eslint-plugin) | 🔧 |
| [quotes](quotes) | [quotes](https://eslint.style/rules/quotes) (@stylistic/eslint-plugin) | 🔧 |
| [rest-spread-spacing](rest-spread-spacing) | [rest-spread-spacing](https://eslint.style/rules/rest-spread-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [semi](semi) | [semi](https://eslint.style/rules/semi) (@stylistic/eslint-plugin) | 🔧 |
| [semi-spacing](semi-spacing) | [semi-spacing](https://eslint.style/rules/semi-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [semi-style](semi-style) | [semi-style](https://eslint.style/rules/semi-style) (@stylistic/eslint-plugin) | 🔧 |
| [space-before-blocks](space-before-blocks) | [space-before-blocks](https://eslint.style/rules/space-before-blocks) (@stylistic/eslint-plugin) | 🔧 |
| [space-before-function-paren](space-before-function-paren) | [space-before-function-paren](https://eslint.style/rules/space-before-function-paren) (@stylistic/eslint-plugin) | 🔧 |
| [space-in-parens](space-in-parens) | [space-in-parens](https://eslint.style/rules/space-in-parens) (@stylistic/eslint-plugin) | 🔧 |
| [space-infix-ops](space-infix-ops) | [space-infix-ops](https://eslint.style/rules/space-infix-ops) (@stylistic/eslint-plugin) | 🔧 |
| [space-unary-ops](space-unary-ops) | [space-unary-ops](https://eslint.style/rules/space-unary-ops) (@stylistic/eslint-plugin) | 🔧 |
| [spaced-comment](spaced-comment) | [spaced-comment](https://eslint.style/rules/spaced-comment) (@stylistic/eslint-plugin) | 🔧 |
| [switch-colon-spacing](switch-colon-spacing) | [switch-colon-spacing](https://eslint.style/rules/switch-colon-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [template-curly-spacing](template-curly-spacing) | [template-curly-spacing](https://eslint.style/rules/template-curly-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [template-tag-spacing](template-tag-spacing) | [template-tag-spacing](https://eslint.style/rules/template-tag-spacing) (@stylistic/eslint-plugin) | 🔧 |
| [wrap-iife](wrap-iife) | [wrap-iife](https://eslint.style/rules/wrap-iife) (@stylistic/eslint-plugin) | 🔧 |
| [wrap-regex](wrap-regex) | [wrap-regex](https://eslint.style/rules/wrap-regex) (@stylistic/eslint-plugin) | 🔧 |
| [yield-star-spacing](yield-star-spacing) | [yield-star-spacing](https://eslint.style/rules/yield-star-spacing) (@stylistic/eslint-plugin) | 🔧 |

## Removed

These rules from older versions of ESLint (before the [deprecation policy](../use/rule-deprecation) existed) have been replaced by newer rules:

| Rule | Replaced by |
|---|---|
| generator-star | [generator-star-spacing](generator-star-spacing) |
| global-strict | [strict](strict) |
| no-arrow-condition | [no-confusing-arrow](no-confusing-arrow), [no-constant-condition](no-constant-condition) |
| no-comma-dangle | [comma-dangle](comma-dangle) |
| no-empty-class | [no-empty-character-class](no-empty-character-class) |
| no-empty-label | [no-labels](no-labels) |
| no-extra-strict | [strict](strict) |
| no-reserved-keys | [quote-props](quote-props) |
| no-space-before-semi | [semi-spacing](semi-spacing) |
| no-wrap-func | [no-extra-parens](no-extra-parens) |
| space-after-function-name | [space-before-function-paren](space-before-function-paren) |
| space-after-keywords | [keyword-spacing](keyword-spacing) |
| space-before-function-parentheses | [space-before-function-paren](space-before-function-paren) |
| space-before-keywords | [keyword-spacing](keyword-spacing) |
| space-in-brackets | [object-curly-spacing](object-curly-spacing), [array-bracket-spacing](array-bracket-spacing), [computed-property-spacing](computed-property-spacing) |
| space-return-throw-case | [keyword-spacing](keyword-spacing) |
| space-unary-word-ops | [space-unary-ops](space-unary-ops) |
| spaced-line-comment | [spaced-comment](spaced-comment) |
| valid-jsdoc |  |
| require-jsdoc |  |
