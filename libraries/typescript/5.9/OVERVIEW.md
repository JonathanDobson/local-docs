# TypeScript 5.9 (5.9.3) — overview

The TypeScript documentation for projects that stay on **5.9**. It is the
typescriptlang.org source (`microsoft/TypeScript-Website`, branch `v2`, CC-BY-4.0) at commit
`0612591` of 2026-02-10, the last one before the website was updated for TypeScript 6.0. The
website was then built with TypeScript 5.9.2; 5.9.3 is a patch release of the same line.

**Use this set, not 7.0, for a project with TypeScript 5.9.** Search with `-l typescript -v 5.9`:
without `-v`, hits from 7.0 come too, and defaults changed in 6.0 (such as `strict`).

## Layout

| Folder | What it holds |
|---|---|
| `content/handbook/handbook-v2/` | The Handbook: Basics, Everyday Types, Narrowing, More on Functions, Object Types, Classes, Modules, `Type Manipulation/` |
| `content/handbook/handbook-v1/` | Older handbook pages (Basic Types, Interfaces, …) |
| `content/handbook/get-started/` | Introductions for JavaScript, Java/C#, functional and new programmers |
| `content/handbook/reference/` | Utility Types, JSX, Enums, Decorators, Declaration Merging, Type Compatibility, … |
| `content/handbook/modules-reference/` | Modules: Theory, Reference (`module`, `moduleResolution`), Choosing Compiler Options, ESM/CommonJS |
| `content/handbook/declaration-files/` | Writing and publishing `.d.ts` files, with templates |
| `content/handbook/javascript/` | Type checking in JavaScript files, JSDoc |
| `content/handbook/project-config/` | `tsconfig.json`, Compiler Options (all CLI flags), Project References, build tools |
| `content/handbook/tutorials/` | React, DOM manipulation, migrating from JavaScript, … |
| `content/tsconfig-reference/options/` | One page per option, ending with its default in 5.9 |
| `content/release-notes/` | "TypeScript X.Y.md" for 1.1 to 5.9 |
| `api/tsconfig.schema.json` | JSON Schema for `tsconfig.json` |

## Where to look for…

- **Basic types, unions, type alias or interface** → `handbook/handbook-v2/Everyday Types.md`
- **Narrowing, type guards, `never`** → `handbook/handbook-v2/Narrowing.md`
- **Generics, `keyof`, conditional and mapped types** → `handbook/handbook-v2/Type Manipulation/`
- **`Partial`, `Pick`, `Omit`, `Record`, `ReturnType`, `Awaited`** → `handbook/reference/Utility Types.md`
- **Props and children of components, `.tsx`, the `jsx` option** → `handbook/reference/JSX.md` (`handbook/tutorials/React.md` is only a list of links). How to type
  props, hooks and events in React is explained in the `react` set, `libraries/react/19/content/learn/typescript.md`
- **What an option does, and its default** → `tsconfig-reference/options/<optionName>.md`
- **`include`, `exclude`, `extends` in `tsconfig.json`** → `handbook/project-config/tsconfig.json.md`
- **`module` and `moduleResolution` (`bundler`, `nodenext`)** → `handbook/modules-reference/Reference.md`, `handbook/modules-reference/guides/Choosing Compiler Options.md`
- **`.d.ts` files** → `handbook/declaration-files/Introduction.md`
- **Checking plain JavaScript** → `handbook/javascript/Type Checking JavaScript Files.md`
- **What is new in 5.9** → `release-notes/TypeScript 5.9.md`

## Version notes

- **Defaults in 5.9:** `strict` is `false`; `strict` turns on nine checks, listed in
  `tsconfig-reference/options/strict.md`. All visible `@types` packages are included unless
  `types` names some (`tsconfig-reference/options/types.md`).
- **New in 5.9:** a shorter `tsc --init` file, `import defer`, `--module node20`, summaries on DOM
  APIs, expandable hovers in editors (`release-notes/TypeScript 5.9.md`).
- What `tsc --init` writes is not the same as the defaults: its file sets options such as
  `strict` explicitly.

## Search tips

- Option pages have the name of the option in camelCase (`verbatimModuleSyntax.md`).
- `// @errors: 2322` and `// ^?` in samples are markers of the website (twoslash), not TypeScript.
- Release-note headings are the names of the features: search the feature plus "release notes".
