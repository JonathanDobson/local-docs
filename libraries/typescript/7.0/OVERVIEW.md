# TypeScript 7.0 (7.0.2) — overview

The official TypeScript documentation as published on typescriptlang.org, taken
from the site's source repo `microsoft/TypeScript-website` (branch `v2`, commit
`4ec663a`, 2026-11-13): the handbook, language reference, modules reference,
declaration-file guides, JavaScript/JSDoc pages, project configuration, the full
TSConfig reference (one page per option) and the release notes for 1.1 through
6.0. The newest release on npm is **7.0.2**, the native (Go) port of the
compiler, but the website has no 7.0 release-notes page yet, so this set adds the
`README.md` and `CHANGES.md` from `microsoft/typescript-go` at tag
`typescript/v7.0.2`. The website text itself describes the **6.0-era** compiler;
TypeScript 7.0 type-checks like 6.0 but removes the options 6.0 deprecated (see
Version notes).

## Layout

| Folder | What it holds |
|---|---|
| `content/docs/get-started/` | "TS for JS Programmers", "TS for the New Programmer", for OOPers, for Functional Programmers |
| `content/docs/handbook-v2/` | The current Handbook: Basics, Everyday Types, Narrowing, More on Functions, Object Types, Classes, Modules, Type Declarations, Understanding Errors |
| `content/docs/handbook-v2/Type Manipulation/` | Generics, `keyof`, `typeof`, indexed access, conditional, mapped and template literal types |
| `content/docs/handbook-v1/` | Legacy handbook pages (front matter `deprecated_by` points to the v2 page) |
| `content/docs/reference/` | Utility Types, Decorators, Enums, JSX, Declaration Merging, Namespaces, Symbols, Triple-Slash Directives, Type Compatibility, Type Inference, Mixins, Iterators and Generators |
| `content/docs/modules-reference/` | Modules Introduction, Theory, Reference (module/moduleResolution modes), guides/Choosing Compiler Options, appendices/ESM-CJS-Interop; `diagrams/` holds mermaid sources |
| `content/docs/declaration-files/` | Writing and publishing `.d.ts` files: Introduction, By Example, Library Structures, Do's and Don'ts, Deep Dive, Publishing, Consumption; `templates/` has `module.d.ts`, `global.d.ts` etc. |
| `content/docs/javascript/` | Type checking JS files, JSDoc Reference, Creating .d.ts files from JS |
| `content/docs/project-config/` | `tsconfig.json`, tsc CLI options table ("Compiler Options.md"), Project References, Configuring Watch, build-tool integration, MSBuild |
| `content/docs/tutorials/` | React, Angular, ASP.NET Core, Babel, Gulp, DOM manipulation, migrating from JavaScript |
| `content/tsconfig-reference/` | `intro.md`, `sections/` (root fields, compilerOptions, watchOptions, typeAcquisition, buildOptions), `categories/` (option lists per category), `options/<optionName>.md` (136 options) |
| `content/release-notes/` | `TypeScript 1.1.md` … `TypeScript 6.0.md` (site release notes) |
| `content/release-notes/typescript-7/` | typescript-go `README.md` (feature status of the native port) and `CHANGES.md` (intentional differences from 6.0) |

Each option page ends with an **Option facts** list (Default, Allowed values,
Related, Released, Recommended, Deprecated) copied from the live site's
generated TSConfig page.

## Where to look for…

| Task | File |
|---|---|
| Learn the type system from scratch | `content/docs/handbook-v2/Basics.md`, `Everyday Types.md`, `Narrowing.md` |
| Generics, conditional, mapped, template literal types | `content/docs/handbook-v2/Type Manipulation/` |
| Built-in utility types (`Partial`, `Pick`, `Omit`, `ReturnType`, `Awaited`, `NoInfer`…) | `content/docs/reference/Utility Types.md` |
| A tsconfig option: what it does, default, allowed values | `content/tsconfig-reference/options/<name>.md` (e.g. `strict.md`, `moduleResolution.md`, `verbatimModuleSyntax.md`) |
| Which `module` / `moduleResolution` to choose | `content/docs/modules-reference/guides/Choosing Compiler Options.md`, `modules-reference/Reference.md` |
| ESM/CommonJS interop, `esModuleInterop` | `content/docs/modules-reference/appendices/ESM-CJS-Interop.md` |
| tsc command-line flags | `content/docs/project-config/Compiler Options.md` |
| Monorepos, `composite`, `tsc --build` | `content/docs/project-config/Project References.md` |
| Writing or publishing `.d.ts` files | `content/docs/declaration-files/`, templates in `declaration-files/templates/` |
| Type-checking JavaScript with JSDoc | `content/docs/javascript/JSDoc Reference.md`, `Type Checking JavaScript Files.md` |
| Decorators (standard and `experimentalDecorators`) | `content/docs/reference/Decorators.md`, release-notes/TypeScript 5.0.md |
| Upgrading to 6.0: new defaults, deprecations | `content/release-notes/TypeScript 6.0.md` ("Breaking Changes and Deprecations in TypeScript 6.0", "Preparing for TypeScript 7.0") |
| What differs in TypeScript 7 (native port) | `content/release-notes/typescript-7/CHANGES.md`, `README.md` |
| When a feature appeared | `content/release-notes/TypeScript X.Y.md`, or "Released" in an option's facts |

## Version notes

- **TypeScript 7.0** is the native port of the compiler (written in Go). The
  typescript-go README says the preview package was `@typescript/native-preview`
  (`npx tsgo`) and that from 7.0 RC on the command is `tsc`. Its feature table
  lists type checking, emit, declaration emit, build mode and incremental builds
  as done, watch mode as a prototype, the language service as in progress and the
  API as "not ready".
- `CHANGES.md` lists intentional changes between "Strada" (the TypeScript-based
  compiler) and "Corsa" (the Go compiler), mostly in JavaScript support: most
  Closure-specific JSDoc features are removed, constructor functions
  (`function C() { this.x = 1 }`) are no longer supported, `@class` /
  `@constructor` no longer make a constructor function, and declaration emit for
  JS differs.
- **TypeScript 6.0** is the transition release. New defaults: `strict` is `true`,
  `module` is `esnext`, `target` is the current-year ES version,
  `noUncheckedSideEffectImports` is `true`, `libReplacement` is `false`, `rootDir`
  defaults to `.` and `types` defaults to `[]`.
- 6.0 deprecations, removed entirely in 7.0: `target: es5`,
  `--downlevelIteration`, `--moduleResolution node` (node10) and `classic`,
  `module` values `amd`/`umd`/`systemjs`, `--baseUrl`, `--esModuleInterop false`,
  `--allowSyntheticDefaultImports false`, `--alwaysStrict false`, `outFile`,
  `module` syntax for namespaces, `asserts` on imports, `no-default-lib`
  directives. In 6.0 they can be silenced with `"ignoreDeprecations": "6.0"`.
- Also new in 6.0: `es2025` target/lib, `Temporal` types, `getOrInsert` /
  `getOrInsertComputed`, `RegExp.escape`, subpath imports starting with `#/`,
  `--stableTypeOrdering` (to compare 6.0 and 7.0 output), `--ignoreConfig`, and
  `dom` lib now includes `dom.iterable`.
- **Stale spots:** the TSConfig option pages were not updated for 7.0, and some
  generated "Option facts" predate the 6.0 defaults (`target.md` says ES5,
  `rootDir.md` says computed from input files). The 6.0 release notes are
  authoritative for defaults.

## Search tips

- File names have spaces and title case (`Everyday Types.md`,
  `TypeScript 5.4.md`); option pages use the exact camelCase option name.
- Code samples contain **twoslash** markers: `// ^?` (show the type here),
  `// @errors: 2322` (the error the sample produces), `// @noErrors`,
  `// @filename: x.ts`. They are site annotations, not TypeScript syntax.
- "Strada" = the old TypeScript-written compiler (5.x/6.0); "Corsa" = the Go
  native port (7.0). `tsgo` was the preview binary name.
- Module resolution modes are written `node10`, `node16`, `nodenext`,
  `bundler`; `module: preserve` pairs with `bundler`.
- Handbook v2 permalinks look like `/docs/handbook/2/...`; v1 pages are legacy.
