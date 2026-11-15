# ESLint 10.15.0

ESLint is the pluggable linter for JavaScript (and, through plugins and
languages, TypeScript, JSON, Markdown and more). This set is the official
documentation for **ESLint v10.15.0** (released 2026-11-13), taken from
`docs/src` in the `eslint/eslint` repository at tag `v10.15.0`. The Eleventy
templates were resolved into plain Markdown: rule pages carry the metadata the
site adds (type, recommended, fixable, suggestions, deprecation, version added,
related rules, further reading), and package-manager tabs became one shell block
listing npm / yarn / pnpm / bun. Release notes for v10.15.0 are included.

## Layout

| Folder | What it holds |
|---|---|
| `content/use/` | User guide: getting started, CLI, core concepts and glossary, formatters, feature flags (`flags.md`), MCP server, bulk suppressions, integrations, troubleshooting, version support, migration guides (`migrate-to-10.0.0.md` … `migrating-to-1.0.0.md`) |
| `content/use/configure/` | Flat config: `configuration-files.md` (the main reference), `language-options.md`, `rules.md` (rule severity, inline `eslint-disable` comments), `plugins.md`, `parser.md`, `ignore.md`, `combine-configs.md`, `debug.md`, `migration-guide.md` (eslintrc → flat config) |
| `content/rules/` | One page per core rule (292 current, 20 removed) plus `index.md`, the rules reference grouped by type with ✅🔧💡❄️ markers |
| `content/extend/` | Plugins, custom rules (`custom-rules.md`, `custom-rule-tutorial.md`), custom parsers, processors, formatters, languages, shareable configs, selectors, scope manager, code path analysis, stats, plugin migration to flat config |
| `content/integrate/` | `nodejs-api.md` — the Node.js API reference (`ESLint`, `loadESLint()`, `SourceCode`, `Linter`, `RuleTester`) — and `integration-tutorial.md` |
| `content/maintain/` | Maintainer process docs (issues, PR review, releases, working groups) |
| `content/about/` | About ESLint |
| `content/release-notes/` | `v10.15.0.md` (GitHub release) and `blog/` (the official release announcement) |

## Where to look for…

| Task | File |
|---|---|
| Install and first config | `content/use/getting-started.md` |
| Config file format, `files`/`ignores`, `basePath`, `extends`, `defineConfig`, TypeScript config files | `content/use/configure/configuration-files.md` |
| Ignoring files (`globalIgnores`, `includeIgnoreFile` for `.gitignore`) | `content/use/configure/ignore.md` |
| Globals, `ecmaVersion`, `sourceType`, parser options | `content/use/configure/language-options.md`, `parser.md` |
| Turning rules on/off, inline `// eslint-disable-next-line` comments | `content/use/configure/rules.md` |
| Migrating from `.eslintrc` to flat config | `content/use/configure/migration-guide.md` |
| Upgrading from v9 to v10 | `content/use/migrate-to-10.0.0.md` |
| Every CLI option (`--fix`, `--fix-type`, `--cache`, `--concurrency`, `--inspect-config`, `--mcp`…) | `content/use/command-line-interface.md` |
| What a given rule does and its options | `content/rules/<rule-name>.md`; list in `content/rules/index.md` |
| Bulk suppressions (`--suppress-all`, `--suppress-rule`, `--prune-suppressions`, `eslint-suppressions.json`) | `content/use/suppressions.md` |
| Feature flags (`--flag`, `ESLINT_FLAGS`) | `content/use/flags.md` |
| Writing a custom rule (`meta`, `create`, `context.report`, fixes, suggestions, `meta.schema`, `meta.defaultOptions`) | `content/extend/custom-rules.md`, `custom-rule-tutorial.md` |
| Writing or publishing a plugin / shareable config | `content/extend/plugins.md`, `shareable-configs.md` |
| Programmatic use: `ESLint` class, `Linter`, `RuleTester` | `content/integrate/nodejs-api.md` |
| Formatter output (built-in formatters, custom formatters) | `content/use/formatters/index.md`, `content/extend/custom-formatters.md` |
| Debugging config resolution | `content/use/configure/debug.md` |
| Node.js versions supported | `content/use/getting-started.md`, `content/use/migrate-to-10.0.0.md` |

## Version notes

- **v10.0.0 breaking changes** (`use/migrate-to-10.0.0.md`): Node.js < v20.19,
  v21 and v23 are no longer supported; the old eslintrc config format is no
  longer supported; config lookup now starts from each linted file's directory
  (the former `v10_config_lookup_from_file` flag is removed and now errors);
  `eslint-env` comments are reported as errors; JSX references are now tracked;
  Jiti < v2.2.0 is no longer supported; `eslint:recommended` adds
  `no-unassigned-vars`, `no-useless-assignment` and `preserve-caught-error`;
  deprecated `context` members and `SourceCode` methods are removed; stricter
  `RuleTester` (valid cases may not have `errors`/`output`); fixer methods
  require string `text`; `Program` node range spans the whole source text. A
  codemod, `@eslint/v9-to-v10-config`, is described there.
- **v10.15.0** (`release-notes/`): faster config resolution via an updated
  `@eslint/config-array`; rule refinements in `accessor-pairs`, `default-case`,
  `func-names`, `no-invalid-this`, `no-prototype-builtins`, `no-shadow`,
  `no-unneeded-ternary`, `no-useless-rename`, `prefer-arrow-callback`.
- Formatting rules (e.g. `indent`, `semi`, `quotes`) are deprecated since
  v8.53.0 and scheduled for removal in v11.0.0; their pages point to
  `@stylistic/eslint-plugin`.
- Only active feature flag at this release: `unstable_native_nodejs_ts_config`.

## Search tips

- "Flat config" = `eslint.config.js` / `.mjs` / `.cjs` / `.ts` / `.mts` / `.cts`,
  an array of **configuration objects**; build it with `defineConfig()` and
  `globalIgnores()` from `"eslint/config"`. "eslintrc" means the removed legacy format.
- The recommended rule set is `js.configs.recommended` from the `@eslint/js`
  package (still called `eslint:recommended` in prose).
- Rule pages: severity is `"off"`/`"warn"`/`"error"` (0/1/2); examples sit in
  `::: incorrect` / `::: correct` blocks; "Rule type" is `problem`,
  `suggestion` or `layout`.
- Inline config is "configuration comments" / "disable directives";
  `linterOptions.reportUnusedDisableDirectives` controls reporting.
- The Node.js API page uses `◆` before each method heading
  (e.g. `◆ eslint.lintFiles(patterns)`).
- Links between pages are site-relative without `.md` (e.g. `../rules/no-undef`).
