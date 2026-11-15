# Vitest 5.1.0

Vitest is the Vite-native test framework (Jest-compatible `expect`, mocking and
snapshots, plus Browser Mode, coverage, benchmarking and type testing). This set
is the official vitest.dev documentation for **Vitest 5.1.0** (npm `latest`,
released 2026-11-02), taken from the `docs/` folder of `vitest-dev/vitest` at
tag `v5.1.0` (commit `7a38449`), with the v5.1.0 GitHub release notes and the
Vitest 5.0 / 5.1 announcement posts. VitePress includes and terminal-output
snippets are inlined; images and the site theme are dropped.

## Layout

| Folder | Holds |
|---|---|
| `content/guide/` | Guides: getting started (`index.md`), features, CLI (`cli.md`, full options table), projects, filtering, coverage, snapshots, reporters, environments, parallelism, performance, debugging, common errors, UI, IDE |
| `content/guide/learn/` | Tutorial track: writing tests, matchers, async, setup/teardown, mock functions, snapshots, debugging, testing with AI |
| `content/guide/mocking/` | Mocking guides: modules, functions, classes, timers, dates, globals, file system, requests |
| `content/guide/browser/` | Browser Mode: setup, component testing, multiple setups, visual regression, ARIA snapshots, trace view, Playwright traces |
| `content/guide/recipes/` | Short recipes (affected tests, wait-for, custom assertions, DB transactions, explicit resources...) |
| `content/guide/migration/` | Migrating to Vitest 5 (`index.md`), from Jest, from Mocha |
| `content/guide/advanced/` | Custom pools, reporters, benchmark providers, running tests programmatically |
| `content/api/` | Test API: `test.md`, `describe.md`, `hooks.md`, `expect.md`, `expect-typeof.md`, `assert.md`, `assert-type.md`, `mock.md`, `vi.md` |
| `content/api/browser/` | Browser Mode API: locators, interactivity (`userEvent`), assertions (`expect.element`), commands, context, React/Vue/Svelte renderers |
| `content/api/advanced/` | Node API: `Vitest` instance, `TestProject`, `TestCase`/`TestModule`/`TestCollection`, reporters, runner, plugin, artifacts, metadata |
| `content/config-api-reference/` | Config reference, one page per option (upstream `docs/config/`; site URL `/config/<option>`); `browser/` holds `browser.*` options; `index.md` explains config files |
| `content/release-notes/` | `v5.1.0.md` (GitHub notes), `blog/vitest-5.md` and `blog/vitest-5-1.md` (announcements) |
| `content/releases.md` | Release cycle and support policy |

## Where to look for...

- **Install / first test** -> `guide/index.md`, `guide/learn/writing-tests.md`
- **Config file (`vitest.config.ts`, `defineConfig`)** -> `config-api-reference/index.md`, then the option's own page (e.g. `config-api-reference/environment.md`, `pool.md`, `coverage.md`)
- **CLI flags** -> `guide/cli.md` (full generated options table)
- **`test`, `describe`, `test.extend` fixtures, `test.each`/`test.for`** -> `api/test.md`, `api/describe.md`, `guide/test-context.md`
- **Matchers / `expect`** -> `api/expect.md`; custom matchers -> `guide/extending-matchers.md`
- **Mocking (`vi.mock`, `vi.fn`, `vi.spyOn`, `vi.hoisted`, `vi.when`)** -> `api/vi.md`, `api/mock.md`, `guide/mocking/modules.md`
- **Fake timers / dates** -> `guide/mocking/timers.md`, `guide/mocking/dates.md`, `config-api-reference/faketimers.md`
- **Monorepos / multiple configs (`projects`)** -> `guide/projects.md`, `config-api-reference/projects.md`
- **Coverage** -> `guide/coverage.md`, `config-api-reference/coverage.md`
- **Browser Mode** -> `guide/browser/index.md`, `config-api-reference/browser/`, `api/browser/locators.md`, `api/browser/interactivity.md`
- **Reporters** -> `guide/reporters.md`; custom ones -> `guide/advanced/reporters.md`, `api/advanced/reporters.md`
- **Type testing (`expectTypeOf`)** -> `guide/testing-types.md`, `api/expect-typeof.md`
- **Run only affected tests** -> `guide/recipes/affected-tests.md`, `config-api-reference/changed.md`
- **Upgrading from 4.x** -> `guide/migration/index.md`; from Jest -> `guide/migration/jest.md`
- **Errors and slow suites** -> `guide/common-errors.md`, `guide/improving-performance.md`, `guide/profiling-test-performance.md`

## Version notes

- **5.0 (breaking, see `guide/migration/index.md`)**: requires Vite >= 6.4.0 and
  Node.js >= 22.12.0; `clearMocks` defaults to `true`; unawaited `resolves` /
  `rejects` / `toMatchFileSnapshot` now fail the test; `expect.poll` rejects on
  timeout; `Matchers<R, T>` / `Assertion<R, T>` typing; `test.sequential` /
  `describe.sequential` removed; `browser.api` replaced by top-level `api`;
  reports and artifacts go to a `.vitest` directory; inline projects inherit the
  root config; locators are strict by default; benchmarking API rewritten;
  new `vi.when` and `--repeats`.
- **5.1 (`release-notes/blog/vitest-5-1.md`)**: `--since-last-run` (experimental,
  built on `experimental.recordDependencies` and an `mtime` VCS provider),
  `--last-failed`, interactive snapshot review, trace view on failure by
  default, trace timeline for Node tests, browser module mocking through an
  import map (`browser.importMapMocks`), experimental `userEvent.pointer`, fake
  timers for `node:timers`, per-attempt results for retries/repeats.
- Version badges in headings appear as raw tags, e.g.
  `<Version>5.0.0</Version>` (added in), `<Experimental />`, `<Deprecated />`.

## Search tips

- Config option pages are named in lower case without separators
  (`clearmocks.md`, `testtimeout.md`, `fileparallelism.md`); nested options
  (`coverage.thresholds.perFile`, `experimental.*`) live on the parent page.
- "Projects" was formerly "workspace" (deprecated since 3.2).
- The `minimal` reporter (alias `agent`) is chosen automatically when Vitest
  detects an AI coding agent.
- Links in pages use site paths: `/config/x` = `config-api-reference/x.md`,
  `/guide/x` = `guide/x.md`, `/api/x` = `api/x.md`.
- Browser Mode assertions use `expect.element(...)`; locators come from `page`
  in `vitest/browser`.
