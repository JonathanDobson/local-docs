# Zod 4.6.7

Zod is a TypeScript-first schema validation library with static type inference.
This set is the complete zod.dev documentation as of the **v4.6.7** release tag
(commit `b500a2ee`), taken from the Fumadocs source in the zod monorepo
(`packages/docs/content`), plus the GitHub release notes for v4.6.0–v4.6.7. It
covers regular Zod ("Zod Classic", `zod`), Zod Mini (`zod/mini`, also published
as `@zod/mini`) and Zod Core (`zod/v4/core`). Zod 3 is covered only through the
migration guide.

## Layout

| Path | What it holds |
|---|---|
| `content/index.mdx` | Intro: features, installation, requirements (TypeScript 5.5+, `strict` mode) |
| `content/basics.mdx` | Defining a schema, `.parse()` / `.safeParse()`, handling `ZodError`, `z.infer` |
| `content/api.mdx` | The big one: every schema type and method (strings, string formats, numbers, objects, unions, records, refinements, codecs, pipes, transforms, defaults, prefaults, catch, branded, readonly, `z.toZod<T>()`, …) |
| `content/error-customization.mdx` | The `error` param, per-parse and global (`z.config()`) error maps, locales, precedence |
| `content/error-formatting.mdx` | `z.treeifyError()`, `z.prettifyError()`, `z.formatError()`, `z.flattenError()` |
| `content/metadata.mdx` | Registries, `.meta()`, `z.globalRegistry`, custom registries |
| `content/json-schema.mdx` | `z.toJSONSchema()` and `z.fromJSONSchema()` |
| `content/codecs.mdx` | `z.codec()`, `.encode()` / `.decode()`, a catalogue of useful codecs |
| `content/compile.mdx` | AOT compilation: `z.compile()`, `import "zod/compile"`, CSP, bundle size, benchmarks |
| `content/ecosystem.mdx` | Third-party libraries (tables rendered from the site's data) |
| `content/library-authors.mdx` | Building libraries on Zod: peer deps, `zod/v4/core`, supporting Zod 3 + 4 and Zod + Zod Mini |
| `content/packages/` | `zod.mdx` (Classic), `mini.mdx` (Zod Mini), `core.mdx` (Zod Core internals: `$ZodType`, checks, issues, errors) |
| `content/v4/` | `index.mdx` Zod 4 release notes; `changelog.mdx` the **v3 → v4 migration guide**; `versioning.mdx` subpath versioning |
| `content/blog/` | zod.dev blog: Zod 4.5 and 4.6 announcement posts, `z.compile()` intro, memory footprint, schema class internals |
| `content/release-notes/` | GitHub release notes `v4.6.0.md` … `v4.6.7.md` |

## Where to look for…

- **Install / requirements** → `content/index.mdx` (Installation, Requirements)
- **First steps: parse, safeParse, infer types** → `content/basics.mdx`
- **A specific schema or method** (`z.email()`, `z.iso.datetime()`, `.extend()`, `.pick()`, `z.discriminatedUnion()`, `z.xor()`, `z.record()`, `.refine()` / `.superRefine()`, `.transform()`, `.default()` vs `.prefault()`) → `content/api.mdx`
- **Custom error messages, i18n / locales** → `content/error-customization.mdx`
- **Turning a `ZodError` into something displayable** → `content/error-formatting.mdx`
- **JSON Schema output or input** → `content/json-schema.mdx`
- **Attaching metadata (title, description, examples)** → `content/metadata.mdx`
- **Bidirectional transforms (string ↔ Date, JSON, bytes)** → `content/codecs.mdx`
- **Making validation faster** → `content/compile.mdx`; `.validate()` → `content/blog/zod-4-6.mdx`, `content/basics.mdx`
- **Zod Mini (tree-shakable functional API) and its differences** → `content/packages/mini.mdx`; most pages show Zod and Zod Mini side by side in `<Tab value="Zod">` / `<Tab value="Zod Mini">` blocks
- **Writing a library that accepts Zod schemas** → `content/library-authors.mdx`, `content/packages/core.mdx`
- **Upgrading from Zod 3** → `content/v4/changelog.mdx` (migration guide), `content/v4/versioning.mdx` (import paths)
- **What changed in 4.5 / 4.6** → `content/blog/zod-4-5.mdx`, `content/blog/zod-4-6.mdx`, `content/release-notes/`

## Version notes

- **4.6** (`content/blog/zod-4-6.mdx`, `content/release-notes/v4.6.0.md`): `.validate()` /
  `z.validate()` boolean validation (a type guard, no `ZodError` built);
  `z.instanceof().properties()` / `z.properties()`; `z.fromJSONSchema()` enforces
  more keywords; `z.iban()`; `z.withParser()` for environments without `new Function`;
  faster CommonJS; fix for a 4.5 memory-retention regression in recursive schemas;
  `@zod/mini` as a standalone package. Behaviour changes flagged ⚠️ in the notes include:
  error maps now run on the first read of `result.error` (lazy `safeParse` errors),
  `z.emoji()` rejects component-only strings, numeric enum options no longer include
  reverse mappings, base64 and email pattern changes, metadata members materialize on first read.
- **4.6.1–4.6.7** are patches (see `content/release-notes/`); 4.6.6 checks array/set/map
  size bounds before parsing elements. Its notes also record that six malicious commits
  pushed to `main` with a compromised credential were reverted and never published to npm.
- **4.5** (`content/blog/zod-4-5.mdx`): `z.compile()` and `import "zod/compile"`,
  `z.creditCard()`, `z.deepPartial()`, `.exactPartial()`, runtime `z.input()` / `z.output()`,
  `z.toZod<T>()`, `z.getDiscriminatedOption()`, symbol keys in `z.object()`; ⚠️ `z.iso.datetime()`
  requires seconds, string length counts code points, `__proto__` is always stripped.
- **Codecs** were introduced in `zod@4.1` (`content/codecs.mdx`).
- **Zod 4 vs 3**: since `zod@4.0.0` the package root exports Zod 4; Zod 3 lives at `"zod/v3"`.
  `"zod/v4"` and `"zod/v4/core"` are permanent subpaths. Zod Mini does not load the English
  locale by default (`z.config(en())` from `"zod/locales"`).

## Search tips

- "Zod Classic" = the regular method-chaining `zod` API; "Zod Mini" = functional API
  (`z.optional(z.string())` instead of `z.string().optional()`).
- Core classes are `$`-prefixed (`$ZodType`, `$ZodObject`, `$ZodError`) and come from `"zod/v4/core"`.
- Error customization uses a unified `error` param (Zod 3's `message`, `errorMap`,
  `invalid_type_error`, `required_error` are covered in the migration guide).
- "Prefault" = a default applied to the input before parsing; "stringbool" = `z.stringbool()`;
  "XOR" = `z.xor()` exclusive unions.
- Pages are MDX: expect `<Tabs>`, `<Callout>` and `<Accordion>` wrappers around normal Markdown.
