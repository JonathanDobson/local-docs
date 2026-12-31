# Vite 8 changelog (8.0.0 to 8.4.6)

## [8.4.6](https://github.com/vitejs/vite/compare/v8.4.5...v8.4.6) (2026-12-24)
### Bug Fixes

* **asset:** cache built URLs by inlining policy
* **asset:** check the loaded module when deciding whether to inline an entry asset
* **bundled-dev:** don't lose an update when a page connects after it
* **config:** preserve `true` when merging `preview.allowedHosts`
* **css:** hit the same-dir fast path in rebaseUrls on Windows
* **deps:** update rolldown-related dependencies
* **dev:** don't inject `require()` into files without import or export
* **dev:** lower standard decorators by default
* **wasm:** handle reserved export names

### Code Refactoring

* **bundled-dev:** remove client IDs from HMR

### Tests

* **build:** fix flaky watch mode `closeBundle` test
* **resolve:** cover link targets with 8.3 short names

## [8.4.5](https://github.com/vitejs/vite/compare/v8.4.4...v8.4.5) (2026-12-21)
### Features

* **css:** support es2026 build target for lightningcss

### Bug Fixes

* **build:** close result on watch errors
* **build:** skip directories when locating license files (fix [#24526](https://github.com/vitejs/vite/issues/24526))
* **css:** preserve bare query flags during stylesheet HMR
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **dev:** enable sourcemap for native dynamic import vars plugin in dev
* **dev:** forward `moduleType` to transform hooks from `this.load()`
* **glob:** only clear the current environment's glob matchers on buildStart
* **resolve:** handle browser field false exclusion in resolvePackageEntry
* **scanner:** don't scan a file twice on Windows when it is also an entry
* **server:** ignore directories in isFileReadable

### Performance Improvements

* **build:** avoid cloning hook options in `injectSsrFlag`
* **build:** avoid quadratic entry chunk lookup in `vite:build-html`

### Miscellaneous Chores

* **deps:** update rolldown-related dependencies

### Code Refactoring

* remove unused resolver functions / parameters
* use `inlineChunks` instead of deprecated `experimentalInlineCommonChunks`

### Tests

* **build:** add CSS reference assertions
* pass timeout as number to `vi.waitFor`

## [8.4.4](https://github.com/vitejs/vite/compare/v8.4.3...v8.4.4) (2026-12-15)
### Features

* point worker options and /public import errors at the source position

### Bug Fixes

* **asset:** watch imported assets in bundled mode
* **bundled-dev:** fallback page races
* **deps:** update rolldown-related dependencies
* **glob:** enable sourcemap for native import glob plugin in dev
* **server:** also apply `server.sourcemapIgnoreList` to `ignoreList`

### Code Refactoring

* **server:** use `environment.warmupRequest` in HTML pre-transform

### Tests

* use for-loop consistently over `describe.for` and `describe.each`

## [8.4.3](https://github.com/vitejs/vite/compare/v8.4.2...v8.4.3) (2026-12-14)
### Features

* **build:** support `chunkImportMap.include` of Rolldown
* **glob:** point parse errors at the offending argument

### Bug Fixes

* add PluginContext.markNotCacheable with a dummy implementation to fix type error
* **build:** escape inline chunk import maps
* **bundled-dev:** handle dev engine rejections after the server is closed
* **bundled-dev:** keep the query and hash on emitted asset URLs
* **bundled-dev:** run plugin transforms on `?url` CSS (fix [#22863](https://github.com/vitejs/vite/issues/22863))
* **bundled-dev:** update `?init` wasm imports when the wasm file changes
* **cli:** clear stale command locks held by inaccessible processes
* **css:** omit generated CSS `?url` modules from sourcemaps
* **deps:** update all non-major dependencies
* **preview:** close the preview server when it fails to start
* **server:** load errors were missing the module id
* **server:** resolve waitForRequestsIdle on close
* **worker:** isolate worker output by build environment (fix [#24405](https://github.com/vitejs/vite/issues/24405))

### Code Refactoring

* vendor etag implementation

## [8.4.2](https://github.com/vitejs/vite/compare/v8.4.1...v8.4.2) (2026-12-08)
### Features

* allow `@vitejs/devtools` 0.9 as peer deps
* **cli:** plugin name on cli startup errors

### Bug Fixes

* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **scanner:** scan imports in Svelte components with `#snippet`

### Performance Improvements

* **build:** skip native transform sourcemaps when `build.sourcemap` is false

### Miscellaneous Chores

* **optimizer:** update outdated esbuild references in scan comments
* update virtual modules convention link

### Code Refactoring

* **scanner:** reset `scriptRE` lastIndex before matching HTML scripts

### Tests

* **dev:** add test for ModuleInfo.meta
* use for-loop consistently over `test.for` and `test.each`

## [8.4.1](https://github.com/vitejs/vite/compare/v8.4.0...v8.4.1) (2026-12-02)
### Features

* **css:** declare style module sizes to Rolldown
* **types:** expose `ResolvedEnvironmentOptions`

### Bug Fixes

* **deps:** update @polka/compression to 1.0.0-next.28
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **dev:** set `external: false` by default for `this.resolve`
* fallback to non-wasm es-module-lexer if wasm simd is not available
* merge environment level configs properly in `mergeConfig`
* treat `bun` as a runtime builtin, not a node builtin

### Performance Improvements

* **build:** avoid the descriptor round-trip when injecting the `ssr` flag

### Miscellaneous Chores

* follow up on es-module-lexer wasm SIMD fallback
* remove stale notes about unsupported rolldown options

### Code Refactoring

* **dev:** options for hooks always exist
* **utils:** replace find with some

### Tests

* close environment properly after tests

### Build System

* remove dead and redundant externals from build config

## [8.4.0](https://github.com/vitejs/vite/compare/v8.3.8...v8.4.0) (2026-11-26)

### Features

* add plugin name to hook errors
* add plugin name to module hook errors
* add `environment.addSafeModule`
* add `server.fs.strict: 'extended'`
* **build:** include worker chunks in manifest
* **build:** support retrying failed CSS preloads
* **cli:** omit `-0` suffix from the first profile file name
* **css:** skip emitting empty CSS files
* **css:** support subpath imports in CSS `url()`
* **environment:** expose build manifest on build environment
* migrate to `dev.sourcemap.css` from `css.devSourcemap`
* **module-runner:** align stacktrace with v8
* **preview:** serve wasm compressed
* register more references to safe modules
* register references in HTML to safe modules
* separate `safeModulePaths` per environment
* show running process for the same project
* stabilize `--configLoader` and deprecate `--configLoader=runner`
* support bundled dev mode in ssr
* **wasm:** support source phase imports

### Bug Fixes

* close server on failed start (fix [#23965](https://github.com/vitejs/vite/issues/23965))
* **css:** dedupe CSS of inlined common chunks when `cssCodeSplit: false`
* **deps:** update all non-major dependencies
* **dev:** register references to safe modules only for `server.fs.strict: 'extended'`
* **html:** keep entry script side effects when another importer loads it first
* keep plugin error messages as thrown
* **optimizer:** detect in-place patch file edits in lockfile hash
* **optimizer:** respect top-level tsconfig option when scanning and bundling deps
* preserve drive letter case in `safeRealpathSync` on Windows
* **server:** allow closing uninitialized `DevEnvironment`
* **server:** keep `this.addWatchFile` in `load` hook on a module's first request
* **build:** keep `magicString` and `ast` in transform hook meta
* **bundled-dev:** load lazy chunks under `base`
* **client:** fallback to waiting on main thread for server start when trusted types are enforced
* **css:** match pure css chunk imports by relative path
* **css:** no-externalize by default even for SSR
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **deps:** update rolldown-related dependencies
* escape import specifiers
* escape imported name in `transformCjsImport`

### Performance Improvements

* **build:** shift source maps for preload rewrites instead of re-tracing them
* **build:** skip build import analysis hooks for unaffected chunks
* **build:** skip terser plugin when terser is not used
* use native binary for getting process start time on windows

### Documentation

* replace stale esbuild references in option JSDoc

### Miscellaneous Chores

* **css:** fix typo in `preliminaryNameToChunkMap`
* add debug log when falling back to powershell for process start time
* **deps:** update dependency es-module-lexer to v3

### Code Refactoring

* **build:** skip license plugin via applyToEnvironment when disabled
* simplify some conditions
* **bundled-dev:** serve the rolldown dev runtime as a single file
* drop unused capture groups in test-only regexes
* remove `optimizeDeps.rollupOptions`

### Build System

* look up dts identifier replacements by imported name

### Beta Changelogs

#### [8.4.0-beta.2](https://github.com/vitejs/vite/compare/v8.4.0-beta.1...v8.4.0-beta.2) (2026-11-25)

See [8.4.0-beta.2 changelog](https://github.com/vitejs/vite/blob/v8.4.0-beta.2/packages/vite/CHANGELOG.md)

#### [8.4.0-beta.1](https://github.com/vitejs/vite/compare/v8.3.8...v8.4.0-beta.1) (2026-11-16)

See [8.4.0-beta.1 changelog](https://github.com/vitejs/vite/blob/v8.4.0-beta.1/packages/vite/CHANGELOG.md)

## [8.3.8](https://github.com/vitejs/vite/compare/v8.3.7...v8.3.8) (2026-11-11)
### Bug Fixes

* **build:** keep `magicString` and `ast` in transform hook meta
* **bundled-dev:** emit assets referenced by inline workers during load
* **config:** skip native loader compat checks for type-only imports
* **css:** reject CSS entrypoints when `build.cssCodeSplit: false`
* **deps:** update all non-major dependencies
* hide console window when running `yarn config get` on Windows

### Performance Improvements

* **css:** import sass once instead of per file
* defer `net use` until a UNC path is resolved on Windows

### Miscellaneous Chores

* **deps:** update dependency @types/node to v26
* enable vitest plugin in Oxlint
* enable vitest style rules in Oxlint
* revert "fix(build): keep `magicString` and `ast` in transform hook meta"

### Code Refactoring

* **optimizer:** use non-capturing group for external types regex

### Tests

* avoid joining logs for assertion

## [8.3.7](https://github.com/vitejs/vite/compare/v8.3.6...v8.3.7) (2026-11-09)
### Bug Fixes

* **deps:** update Rolldown to v1.2.18

### Miscellaneous Chores

* enable more lint rules

### Tests

* use `onTestFinished` for tear downs

### Build System

* generate sourcemaps in shim-deps plugin

## [8.3.6](https://github.com/vitejs/vite/compare/v8.3.5...v8.3.6) (2026-11-05)
### Bug Fixes

* await overlapping plugin container close calls
* **build:** resolve dynamic imports with queries appended when collecting CSS dependencies
* **build:** use stable module ids in chunk import map hash signatures (fix [#23975](https://github.com/vitejs/vite/issues/23975))
* **bundled-dev:** allow named imports from Node built-ins
* **bundled-dev:** reload when hmr cannot run an entry again
* **deps:** update `@rollup/plugin-alias` to v6.0.1
* **deps:** update all non-major dependencies
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **deps:** update rolldown-related dependencies
* **dev:** escape ANSI escape sequence for `server.forwardConsole`
* **html:** remove adjacent module tags on the first line
* ignore pnpm's .modules.yaml as a Vite Task input
* **optimizer:** detect cache dir precisely
* **optimizer:** resolve subpath imports (#) with Vite's resolver
* respect `build.sourcemap` from environment
* **server:** escape HTML attributes
* **server:** preserve `$` patterns in static alias replacements
* **ssr:** convert external require against built-in modules to import for `ssr.target=webworker`
* use top-level `input` for SSR build when `build.ssr: true`
* **wasm:** reject `.wasm` outside `server.fs`
* watch files that have a query or hash referenced with `new URL(..., import.meta.url)`
* **worker:** keep chunks conflicted with unused workers that are still used by a live worker

### Performance Improvements

* **build:** remove preload link listeners on settle (fix [#23920](https://github.com/vitejs/vite/issues/23920))
* **css:** index rendered modules once per output for `cssScopeTo`

### Miscellaneous Chores

* align charset case

### Build System

* generate sourcemaps in import-meta-current-dirname plugin

## [8.3.5](https://github.com/vitejs/vite/compare/v8.3.4...v8.3.5) (2026-10-21)
### Bug Fixes

* **build:** handle missing chunk import maps
* **build:** include preload dependencies to chunk import map hashing
* **bundled-dev:** apply `server.origin` to asset URLs
* **bundled-dev:** declare utf-8 charset in fallback page
* **bundled-dev:** ignore build.chunkImportMap
* **bundled-dev:** include user `import.meta.env.*` defines in the `import.meta.env` object
* **bundled-dev:** map forwarded error stacks through the bundle source maps
* **bundled-dev:** normalize served output files
* **bundled-dev:** stop hmr propagation at modules that are no longer imported
* **css:** don't fail on a literal `%` in `url()`
* **deps:** update all non-major dependencies
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **deps:** update rolldown-related dependencies
* **optimizer:** fall back to yarn.lock for lockfile hash
* **optimizer:** scan `oxc.jsxInject` imports
* **optimizer:** skip patches dir check for yarn.lock fallback
* **optimizer:** skip patches dir hash for nub lockfile
* **resolve:** support subpath imports with multiple `#`
* **resolve:** update resolve.exports to 2.0.4
* **server:** handle socket errors on upgrade requests not taken by the HMR server
* **server:** only strip base when path matches a full segment

### Performance Improvements

* **ssr:** extract inline source maps without a regexp

### Miscellaneous Chores

* migrate to Oxlint

### Code Refactoring

* **deps:** replace `@vercel/detect-agent` with `std-env`
* **dev:** consolidate moduleURL to file path utilities
* **dev:** separate import resolution from URL conversion
* **dev:** share ModuleURL and BrowserURL conversions
* **dev:** use ModuleURLs throughout HTML transforms

## [8.3.4](https://github.com/vitejs/vite/compare/v8.3.3...v8.3.4) (2026-10-08)
### Features

* **bundled-dev:** support `import.meta.hot.acceptExports`

### Bug Fixes

* avoid mutating hmr defaults (fix [#23575](https://github.com/vitejs/vite/issues/23575))
* **build:** correct preloads when chunkImportMap is enabled with non-root base
* **build:** wait for in-flight stylesheets in preload helper (fix [#23652](https://github.com/vitejs/vite/issues/23652))
* **bundled-dev:** serve `/@vite/client` and stub `@vite/env`
* **client:** skip rewriting unchanged adopted styles
* **css:** resolve imported preprocessors from their file path with lightningcss
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **dev:** a restart requested during a restart used to be dropped (fix [#23392](https://github.com/vitejs/vite/issues/23392))
* don't treat modules ending with js-like query as js
* **html:** avoid adding filesystem root to watcher
* **html:** skip caching CSS of chunks in a cycle (fix [#23628](https://github.com/vitejs/vite/issues/23628))
* **optimizer:** scan deep imports with custom extensions
* remove input option unescaping for now
* **server:** match static aliases on path boundaries
* **watcher:** normalize file before root check in `ensureWatchedFile`

### Performance Improvements

* **module-runner:** skip cloning call sites that have no source map

### Code Refactoring

* **bundled-dev:** import CSS HMR helpers from `/@vite/client`

## [8.3.3](https://github.com/vitejs/vite/compare/v8.3.2...v8.3.3) (2026-10-06)
### Bug Fixes

* **deps:** update launch-editor to v2.14.2
* **html:** filename passed to transformIndexHtml should not include queries
* **server:** check `fs.serve` for `?vite-wasm-instance`
* **server:** store ids to `safeModulePaths` rather than URLs

## [8.3.2](https://github.com/vitejs/vite/compare/v8.3.1...v8.3.2) (2026-10-01)
### Bug Fixes

* **build:** preload CSS correctly when `renderBuiltUrl` returns URLs with queries
* **bundled-dev:** serve lazy chunk sourcemaps
* **bundled-dev:** serve the rolldown runtime from the installed rolldown
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **html:** resolve percent-encoded srcset urls
* limit size of object and array printing via `forwardConsole`
* merge `build.rolldownOptions.output.minify` correctly
* **optimize-deps:** avoid "unsupported" warnings for browser:false mappings
* **optimizer:** preserve excluded optional peer require fallbacks
* pass queries to `renderBuiltUrl`
* **server:** handle file watcher errors without crashing
* **server:** release previous environments after initialization
* **ssr:** encode whitespace in module runner sourceURL
* **worker:** align worker urls in client and server when using terser

### Performance Improvements

* avoid encoding intermediate source maps
* **build:** avoid quadratic link scan in the preload helper
* only register time middleware when debug logging is enabled

### Documentation

* fix dead og-image PNG links in vite6/vite7 changelog entries

### Miscellaneous Chores

* **deps:** update vitest monorepo to v5

### Code Refactoring

* use `tinyexec` instead of `cross-spawn`

### Tests

* **bundled-dev:** accept a rolldown dev runtime with no helper imports

## [8.3.1](https://github.com/vitejs/vite/compare/v8.3.0...v8.3.1) (2026-09-24)
### Bug Fixes

* **deps:** update all non-major dependencies
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* handle `server.ws: false` in mergeConfig
* merge `build.rolldownOptions.output.comments` correctly
* **optimizer:** don't skip imports whose binding starts with type
* **optimizer:** resolve pending discovered dep processing on close before init
* **server:** avoid reinitializing watcher when adding file after server close
* **sourcemap:** skip URL source roots when injecting sources content

### Miscellaneous Chores

* merge prereleases in changelog
* **optimizer:** add debug log when waiting for dep before init
* update `optimizeDeps.include` comment

### Code Refactoring

* assets regexp use non-capture
* remove duplicate configurations
* replace `find` with `some`

## [8.3.0](https://github.com/vitejs/vite/compare/v8.2.2...v8.3.0) (2026-09-10)

### Features

* **build:** avoid settling seen preload dependencies for performance
* **devtools:** enable dev server integration
* accept Rolldown watch options in `server.watch`
* add closeServer and closePreviewServer hooks
* add top-level `tsconfig` option
* add warning for unsupported hooks in plugin returned from `applyToEnvironment` hook
* **cli:** support naming the CPU profile via --profile [name]
* **config:** warn on named imports from JSON modules
* **css:** minify style tag
* searched params attached to workers are now preserved
* support subpath imports in dynamic import statements
* use `import.meta.ROLLDOWN_FILE_URL_*` for assets in JS
* use `import.meta.ROLLDOWN_FILE_URL_*` for other plugins
* **worker:** remove worker chunk if it's detected that it's not referenced

### Bug Fixes

* handle CRLF line endings in code frame positions
* only treat whole `node_modules` path segments as dependencies (fix [#17467](https://github.com/vitejs/vite/issues/17467))
* **build:** keep hash placeholders as-is in `resolveFileUrl` hook
* **bundled-dev:** mark payload delivered on client report
* **deps:** update all non-major dependencies
* **html:** don't inline preload link targets (fix [#13355](https://github.com/vitejs/vite/issues/13355))
* resolve the actual package root in findNearestMainPackageData for nested package.json
* shortcuts extend error
* **config:** close bundles when generation fails
* **css:** keep newline-separated srcset candidates intact
* **deps:** update all non-major dependencies
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **deps:** update rolldown-related dependencies
* **dev:** run closeBundle after buildEnd failure
* **hmr:** handle `import.meta.hot.invalidate` in virtual module
* **utils:** handle dot in srcset density descriptor
* **utils:** match timestamp query parameter with proper delimiters

### Performance Improvements

* **proxy:** pre-compile context matchers at server creation

### Miscellaneous Chores

* introducing `@e18e/eslint-plugin`
* remove unnecessary comment
* delete unused `PluginContainerOptions`
* use oxfmt `sortImports`

### Code Refactoring

* delete unused `esbuildPlugin`
* exclude postfix from `__VITE_ASSET__`
* remove HmrUrl concept
* use `urlId` of `import.meta.ROLLDOWN_FILE_URL` in wasm plugin

### Tests

* add `renderBuiltUrl` change changes hash

### Beta Changelogs

#### [8.3.0-beta.1](https://github.com/vitejs/vite/compare/v8.3.0-beta.0...v8.3.0-beta.1) (2026-09-07)

See [8.3.0-beta.1 changelog](https://github.com/vitejs/vite/blob/v8.3.0-beta.1/packages/vite/CHANGELOG.md)

#### [8.3.0-beta.0](https://github.com/vitejs/vite/compare/v8.2.2...v8.3.0-beta.0) (2026-09-02)

See [8.3.0-beta.0 changelog](https://github.com/vitejs/vite/blob/v8.3.0-beta.0/packages/vite/CHANGELOG.md)

## [8.2.2](https://github.com/vitejs/vite/compare/v8.2.1...v8.2.2) (2026-08-20)
### Features

* **deps:** widen `@vitejs/devtools` peer range to v0.5.0

### Bug Fixes

* **bundled-dev:** handle lazy request error
* **bundled-dev:** hot update through circular imports instead of reloading
* **config:** resolve sourcemap paths against sourcemap location
* **css:** don't pass empty targets to lightningcss
* **define:** fix match escaped dots to support $-prefixed define keys
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **module-runner:** exclude completed modules from in-flight cycle detection (fix [#22999](https://github.com/vitejs/vite/issues/22999))
* **optimizer:** close custom extension analysis bundles
* reduce Windows 8.3-short-name detection false-positives
* respect `resolve.preserveSymlinks` when resolving root (fix [#23197](https://github.com/vitejs/vite/issues/23197))
* **ssr:** rewrite computed key of destructing parameter
* **vite:** update outdated upstream file links in license comments

### Documentation

* **build:** note cssTarget precedence

### Miscellaneous Chores

* fix ts errors in build test cases

### Code Refactoring

* use JSON import attributes instead of readFileSync in constants
* use named regex constants over inline literals

### Tests

* **define:** close rolldown bundler after generate
* **module-runner:** add TLA circular import case
* **module-runner:** simplify server-hmr tests
* **ssr:** add destructing assignment case for moduleRunnerTransform

### Build System

* use JSON import attributes instead of readFIleSync in rolldown configs

## [8.2.1](https://github.com/vitejs/vite/compare/v8.2.0...v8.2.1) (2026-08-06)
### Bug Fixes

* **build:** make client chunkImportMap work with `sharedPlugins: true`
* **bundled-dev:** inject client script tag before chunk scripts
* **css:** don't re-run lightningcss visitor during minify (fix [#23146](https://github.com/vitejs/vite/issues/23146))
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* don't mutate the user config when resolving the lib entry from the top-level `input`
* handle shebang ending with uncommon line terminators
* **server:** use a random port when port is 0

### Performance Improvements

* **css:** look up pure CSS chunks through a Set

### Documentation

* **build:** fix incomplete `@default` for build.minify

### Miscellaneous Chores

* **deps:** update dependency rolldown-plugin-dts to ^0.28.0
* **deps:** update dependency strip-literal to v4

### Code Refactoring

* **bundled-dev:** avoid injecting server values in the bundle
* **bundled-dev:** remove rolldown lazy stub module workaround

### Tests

* **bundled-dev:** enable sourcemap playgrounds
* reduce logs

## [8.2.0](https://github.com/vitejs/vite/compare/v8.1.5...v8.2.0) (2026-07-30)

### Features

* add `input` to `server.fs.allow`
* **bundled-dev:** reload once after rebuild instead of via the fallback page
* **bundled-dev:** support worker file update accepted by HMR
* **config:** include column in config incompatibility location
* **dev:** resolve interface name for explicit host in network URLs
* add `input` option
* **config:** warn features incompatible with native loader in bundle loader
* **css:** export PostCSS config type for type-safe configs
* **dev:** label network URLs with their interface name
* **optimizer:** support aube lockfile
* **optimizer:** support nub lockfile
* update rolldown-related dependencies and use client-side HMR in bundled-dev
* **wasm:** expand test suite, unwrap WebAssembly.Global and enable js-string builtins

### Bug Fixes

* **bundledDev:** print build errors to the terminal when an HMR update fails
* **deps:** update all non-major dependencies
* **hmr:** preserve environment snapshot during server restart
* **importAnalysis:** interop imports injected into optimized dep files by plugins
* **module-runner:** keep stack trace interception working when `Object.prototype` is frozen
* **server:** strip base in indexHtml module graph lookup
* support resolving top-level input option with plugins
* **build:** map CSS chunks in chunk import maps (fix [#22946](https://github.com/vitejs/vite/issues/22946))
* **config:** exclude virtual modules from native config compat check
* **css:** rewrite urls in OnceExit-injected content
* **deps:** update all non-major dependencies
* **deps:** update dependency magic-string to v1
* **hmr:** remove hot data after prune
* resolve root to real path

### Performance Improvements

* **config:** skip native config compat check when warning is ignored
* **optimizer:** check popular package manager lockfiles first

### Documentation

* **config:** correct cacheDir default fallback description
* remove `@experimental` from `resolve.tsconfigPaths` JSDoc

### Miscellaneous Chores

* fix ts erros in test cases

### Tests

* config CJS module vars in ESM case

### Beta Changelogs

#### [8.2.0-beta.0](https://github.com/vitejs/vite/compare/v8.1.5...v8.2.0-beta.0) (2026-07-22)

See [8.2.0-beta.0 changelog](https://github.com/vitejs/vite/blob/v8.2.0-beta.0/packages/vite/CHANGELOG.md)

## [8.1.5](https://github.com/vitejs/vite/compare/v8.1.4...v8.1.5) (2026-07-16)
### Bug Fixes

* **bundled-dev:** avoid duplicated `buildEnd`
* **client:** overlay error message format align rolldown
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **module-runner:** don't crash stack-trace source mapping when globalThis.Buffer is absent
* **optimizer:** respect importer module format for dynamic import interop with CJS deps
* **ssr:** scope switch-case declarations to the switch, not the function

### Documentation

* **build:** fix incorrect `@default` for build.cssMinify
* **build:** fix incorrect `@default` for build.lib.formats

### Tests

* avoid scanner scanning all files under `__tests__`

## [8.1.4](https://github.com/vitejs/vite/compare/v8.1.3...v8.1.4) (2026-07-09)
### Features

* **legacy:** prefer oxc as minifier (fix [#21973](https://github.com/vitejs/vite/issues/21973))

### Bug Fixes

* **build:** add workaround for building on stackblitz
* **build:** keep `import.meta.url` in preload function as-is
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* **html:** avoid backtracking in import-only check
* **optimizer:** avoid optimizer run for transform request before init
* **ssr:** align named export function call stacktrace column with Node
* strip pure CSS chunk imports when chunkImportMap is enabled

### Documentation

* fix incorrect `@default` for `server.cors`

### Miscellaneous Chores

* **deps:** update dependency postcss-modules to v9

### Code Refactoring

* eliminate ineffectiveDynamicImport warn

### Tests

* avoid warnings

### Build System

* remove the custom onLog function
* replace deprecated `onwarn` with `onLog`

## [8.1.3](https://github.com/vitejs/vite/compare/v8.1.2...v8.1.3) (2026-07-02)
### Bug Fixes

* **css:** inject inlined CSS after the shebang line
* **deps:** bump `es-module-lexer` to 2.3.0
* preload css for nested dynamic imports
* **ssr:** correct stacktrace column position for first line

## [8.1.2](https://github.com/vitejs/vite/compare/v8.1.1...v8.1.2) (2026-06-30)
### Bug Fixes

* **deps:** revert es-module-lexer to 2.1.0
* restore, "fix: resolve pnpm .modules.yaml from workspace root instead of cwd"
* revert, "fix: escape ids with multiple null bytes"
* revert, "fix: resolve pnpm .modules.yaml from workspace root instead of cwd"

## [8.1.1](https://github.com/vitejs/vite/compare/v8.1.0...v8.1.1) (2026-06-30)
### Features

* update dynamic import warning to link to Vite docs

### Bug Fixes

* **bundled-dev:** avoid stack overflow on `import.meta.hot.invalidate()`
* **bundled-dev:** serve assets emitted during HMR/lazy compile
* **bundledDev:** skip plugin transform hooks for rolldown-lazy stub modules
* **css:** preserve dollar signs in external `@import` urls with lightningcss
* **css:** resolve tsconfig paths in CSS and Sass [@import](https://github.com/import)
* **deps:** update all non-major dependencies
* **deps:** update all non-major dependencies
* **deps:** update rolldown-related dependencies
* escape ids with multiple null bytes
* hide console window when running 'net use' on Windows
* ignore bundled config temp dir
* invert `esbuild.jsxSideEffects` when converting to `oxc.jsx.pure`
* **optimize-deps:** ignore `ERR_CLOSED_SERVER` in scanner
* **optimizer:** scanner should resolve `input` from `root`
* resolve pnpm .modules.yaml from workspace root instead of cwd
* return sourcemap field from some plugins that were lacking
* **server:** handle malformed URI in indexHtmlMiddleware

### Miscellaneous Chores

* improve dependency optimizer messages

### Code Refactoring

* **css:** remove lightningcss null byte bug workaround
* use pre-defined environments variable to avoid duplicate `Object.values` calls

### Tests

* enable "manual chunk path" test and remove "worker.format error" test

## [8.1.0](https://github.com/vitejs/vite/compare/v8.0.16...v8.1.0) (2026-06-23)

### Features

* extend `server.fs.deny` list with common files
* update rolldown to 1.1.2
* use `~` for Rolldown
* `import.meta.glob` support `caseSensitive` option
* add warning to discourage Vite with yarn pnp
* **build:** chunk importmap
* **css:** support lightningcss plugin dependency
* **deps:** bump @vitejs/devtools peer dependency version
* **html:** add `html.additionalAssetSources` option
* integrate with Vite Task for zero-config build caching
* rename `server.hmr` options to `server.ws` options
* **server:** support multiple hosts in __VITE_ADDITIONAL_SERVER_ALLOWED_HOSTS
* track dependencies when loading config with native
* **types:** add more precise typing for known `query` types to match known `as` types
* update rolldown to 1.1.1
* **wasm:** direct .wasm imports (WASM ESM Integration)

### Bug Fixes

* **bundled-dev:** errors should be kept when incremental build fails
* cache falsy values in perEnvironmentState
* **glob:** respect caseSensitive option in hmr matcher
* **html:** omit nonce on import map when cspNonce is unset
* **optimizer:** skip null-valued exports in expandGlobIds glob resolution
* resolved build options should be kept as a getter
* **server:** handle malformed URI in memory files middleware
* use literal envPrefix queries for Vite Task
* warn on deprecated envFile
* apply correct fs restrictions for pnpm gvs
* **css:** support external CSS with lightningcss
* **deps:** update all non-major dependencies
* **deps:** update all non-major dependencies
* **html:** insert import map before modulepreload that is not self-close tag
* **optimizer:** preserve sourcemaps for transformed optimized deps with follow-up transforms
* use node_modules/.vite as cacheDir when node_modules exists

### Documentation

* clarify `loadEnv` merges `process.env`

### Miscellaneous Chores

* bundle ViteTask client
* clean up eslint config
* correct `parseAst`/`parseAstAsync` deprecation hints
* update `create-react-app` links
* update `es-module-lexer` to 2.0.0

### Code Refactoring

* **client:** inline dev-id value in CSS selector
* remove unused removeRawQuery util
* use `rolldownOptions` property for chunkImportMap
* include optional `bundledDev` in `DevEnvironment` instead of having a separate FBM `DevEnvironment`
* match import glob common base by path segment correctly
* use rolldownOptions where possible

### Beta Changelogs

#### [8.1.0-beta.0](https://github.com/vitejs/vite/compare/v8.0.16...v8.1.0-beta.0) (2026-06-15)

See [8.1.0-beta.0 changelog](https://github.com/vitejs/vite/blob/v8.1.0-beta.0/packages/vite/CHANGELOG.md)

## [8.0.16](https://github.com/vitejs/vite/compare/v8.0.15...v8.0.16) (2026-06-01)
### Bug Fixes

* **deps:** reject UNC paths for launch-editor-middleware
* reject windows alternate paths

## [8.0.15](https://github.com/vitejs/vite/compare/v8.0.14...v8.0.15) (2026-06-01)
### Features

* send 408 on request timeout
* update rolldown to 1.0.3

### Bug Fixes

* capitalize error messages and remove spurious space in parse error
* **deps:** update all non-major dependencies
* **dev:** fix html-proxy cache key mismatch for /@fs/ HTML paths
* **glob:** error on relative glob in virtual module when no files match
* **optimizer:** close the rolldown bundle when write() rejects
* **resolve:** provide onWarn for viteResolvePlugin in JS plugin containers

### Miscellaneous Chores

* **deps:** update rolldown-related dependencies

### Code Refactoring

* correct logic in `collectAllModules` function

## [8.0.14](https://github.com/vitejs/vite/compare/v8.0.13...v8.0.14) (2026-05-21)
### Features

* update rolldown to 1.0.2

### Bug Fixes

* **deps:** update all non-major dependencies
* **dev:** handle errors when sending messages to vite server
* **html:** handle trailing slash paths in transformIndexHtml
* **optimizer:** pass oxc jsx options to transformSync in dependency scan                                                           

### Miscellaneous Chores

* **deps:** update rolldown-related dependencies
* remove irrelevant commits from changelog

### Code Refactoring

* **glob:** do not rewrite import path for absolute base

### Tests

* **css:** sass does not use main field

## [8.0.13](https://github.com/vitejs/vite/compare/v8.0.12...v8.0.13) (2026-05-14)
### Features

* **bundled-dev:** add lazy bundling support
* **optimizer:** improve the esbuild plugin converter to pass some properties of build result to `onEnd`
* update rolldown to 1.0.1

### Bug Fixes

* **build:** copy public directory after building same environment with `write=false`
* **css:** await sass/less/styl worker disposal on teardown (fix [#22274](https://github.com/vitejs/vite/issues/22274))
* **css:** keep deprecated `name`/`originalFileName` in synthetic `assetFileNames` call
* make `isBundled` per environment
* **ssr:** avoid rewriting labels that collide with imports

### Miscellaneous Chores

* remove irrelevant commits from changelog
* update changelog

## [8.0.12](https://github.com/vitejs/vite/compare/v8.0.11...v8.0.12) (2026-05-11)
### Features

* update rolldown to 1.0.0

### Bug Fixes

* **deps:** update all non-major dependencies
* **module-runner:** prevent partial-exports race on concurrent imports of in-flight invalidated re-export chains
* refer to `rolldownOptions` instead of deprecated `rollupOptions` in messages
* **worker:** apply `build.target` to worker bundle
* **worker:** forward define to worker bundle transform

### Miscellaneous Chores

* **deps:** update dependency eslint-plugin-n to v18
* **deps:** update rolldown-related dependencies

## [8.0.11](https://github.com/vitejs/vite/compare/v8.0.10...v8.0.11) (2026-05-07)
### Features

* update rolldown to 1.0.0-rc.18

### Bug Fixes

* **deps:** update all non-major dependencies
* **deps:** update all non-major dependencies
* **glob:** align hmr matcher options with glob enumeration
* make separate object instance for each environment

### Documentation

* **create-vite:** list react-compiler templates in README
* explain mergeConfig skips null/undefined
* mention native config loader in CLI options
* update evan's x handle

### Miscellaneous Chores

* **deps:** update dependency tsdown to ^0.21.10
* **deps:** update rolldown-related dependencies
* **deps:** update transitive packages to fix npm audit alerts

### Code Refactoring

* devtools integration
* remove unnecessary async
* show direct path type in bad character warning

### Tests

* **create-vite:** use short help alias

## [8.0.10](https://github.com/vitejs/vite/compare/v8.0.9...v8.0.10) (2026-04-23)
### Features

* update rolldown to 1.0.0-rc.17

### Bug Fixes

* `hmrClient.logger.debug` and `hmrClient.logger.error` looked different from other HMR logs
* **css:** show filename in CSS minification warnings for `.css?inline`
* **optimizer:** allow user transform.target to override default in optimizeDeps
* remove format sniffing module resolution from JS resolver

### Code Refactoring

* enable some typecheck rules
* typecheck client directory

## [8.0.9](https://github.com/vitejs/vite/compare/v8.0.8...v8.0.9) (2026-04-20)
### Features

* update rolldown to 1.0.0-rc.16

### Bug Fixes

* allow binding when strictPort is set but wildcard port is in use
* **build:** emptyOutDir should happen for watch rebuilds
* **bundled-dev:** reject requests to HMR patch files in non potentially trustworthy origins
* **css:** use unique key for cssEntriesMap to prevent same-basename collision
* **deps:** update all non-major dependencies
* **deps:** update all non-major dependencies
* detect Deno workspace root (fix [#22237](https://github.com/vitejs/vite/issues/22237))
* **dev:** handle errors in `watchChange` hook
* **optimizer:** handle more chars that will be sanitized
* skip fallback sourcemap generation for `?raw` imports

### Documentation

* align the descriptions in READMEs
* fix reuses wording in dev environment comment
* fix wording in sass error comment
* update build CLI defaults

### Miscellaneous Chores

* **deps:** update dependency dotenv-expand to v13

## [8.0.8](https://github.com/vitejs/vite/compare/v8.0.7...v8.0.8) (2026-04-09)
### Features

* update rolldown to 1.0.0-rc.15

### Bug Fixes

* avoid `dns.getDefaultResultOrder` temporary
* **ssr:** class property keys hoisting matching imports

## [8.0.7](https://github.com/vitejs/vite/compare/v8.0.6...v8.0.7) (2026-04-07)
### Bug Fixes

* use sync dns.getDefaultResultOrder instead of dns.promises

## [8.0.6](https://github.com/vitejs/vite/compare/v8.0.5...v8.0.6) (2026-04-07)
### Features

* update rolldown to 1.0.0-rc.13

### Bug Fixes

* **css:** avoid mutating sass error multiple times
* **optimize-deps:** hoist CJS interop assignment

### Performance Improvements

* early return in `getLocalhostAddressIfDiffersFromDNS` when DNS order is `verbatim`

### Miscellaneous Chores

* **create-vite:** remove unnecessary DOM.Iterable
* replace remaining prettier script

## [8.0.5](https://github.com/vitejs/vite/compare/v8.0.4...v8.0.5) (2026-04-06)
### Bug Fixes

* apply server.fs check to env transport
* avoid path traversal with optimize deps sourcemap handler
* check `server.fs` after stripping query as well
* disallow referencing files outside the package from sourcemap

## [8.0.4](https://github.com/vitejs/vite/compare/v8.0.3...v8.0.4) (2026-04-06)
### Features

* allow esbuild 0.28 as peer deps
* **hmr:** truncate list of files on hmr update
* **optimizer:** log when dependency scanning or bundling takes over 1s

### Bug Fixes

* `hasBothRollupOptionsAndRolldownOptions` should return `false` for proxy case
* add types for `vite/modulepreload-polyfill`
* **deps:** update all non-major dependencies
* **deps:** update all non-major dependencies
* **resolve:** resolve tsconfig paths starting with `#`
* **ssr:** use browser platform for webworker SSR builds (fix [#21969](https://github.com/vitejs/vite/issues/21969))

### Documentation

* add `environment.fetchModule` documentation

### Miscellaneous Chores

* **deps:** update rolldown-related dependencies

### Code Refactoring

* upgrade to typescript 6

## [8.0.3](https://github.com/vitejs/vite/compare/v8.0.2...v8.0.3) (2026-03-26)
### Features

* update rolldown to 1.0.0-rc.12

### Bug Fixes

* **html:** cache unfiltered CSS list to prevent missing styles across entries
* **module-runner:** handle non-ascii characters in base64 sourcemaps
* **module-runner:** skip re-import if the runner is closed
* **optimizer:** scan is not resolving sub path import if used in a glob import
* **ssr:** ssrTransform incorrectly rewrites `meta` identifier inside `import.meta` when a binding named `meta` exists

### Miscellaneous Chores

* **deps:** bump picomatch from 4.0.3 to 4.0.4

### Tests

* **html:** add tests for `getCssFilesForChunk`

## [8.0.2](https://github.com/vitejs/vite/compare/v8.0.1...v8.0.2) (2026-03-23)
### Features

* update rolldown to 1.0.0-rc.11

### Bug Fixes

* **deps:** update all non-major dependencies

### Miscellaneous Chores

* **deps:** update dependency @vitejs/devtools to ^0.1.5

## [8.0.1](https://github.com/vitejs/vite/compare/v8.0.0...v8.0.1) (2026-03-19)
### Features

* update rolldown to 1.0.0-rc.10

### Bug Fixes

* **bundled-dev:** properly disable `inlineConst` optimization
* **css:** lightningcss minify failed when `build.target: 'es6'`
* **deps:** update all non-major dependencies
* **dev:** always use ESM Oxc runtime
* **dev:** handle concurrent restarts in `_createServer`
* handle `+` symbol in package subpath exports during dep optimization
* improve `no-cors` request block error
* use precise regexes for transform filter to avoid backtracking
* **worker:** `require(json)` result should not be wrapped
* **worker:** make worker output consistent with client and SSR

### Miscellaneous Chores

* add changelog rearrange script
* **deps:** bump required `@vitejs/devtools` version to 0.1+
* **deps:** update rolldown-related dependencies
* rearrange 8.0 changelog
* rearrange 8.0 changelog

## [8.0.0](https://github.com/vitejs/vite/compare/v8.0.0-beta.18...v8.0.0) (2026-03-12)

![Vite 8 is here!](../../docs/public/og-image-announcing-vite8.webp)

Today, we're thrilled to announce the release of the next Vite major:

- **[Vite 8.0 announcement blog post](https://vite.dev/blog/announcing-vite8.html)**
- [Docs](https://vite.dev/) (translations: [简体中文](https://cn.vite.dev/), [日本語](https://ja.vite.dev/), [Español](https://es.vite.dev/), [Português](https://pt.vite.dev/), [한국어](https://ko.vite.dev/), [Deutsch](https://de.vite.dev/), [فارسی](https://fa.vite.dev/))
- [Migration Guide](https://vite.dev/guide/migration.html)

### ⚠ BREAKING CHANGES

* remove `import.meta.hot.accept` resolution fallback
* update default browser target
* the epic `rolldown-vite` merge

### Features

- update rolldown to 1.0.0-rc.9
- warn when `vite-tsconfig-paths` plugin is detected
- **css:** support es2025 build target for lightningcss
- forward browser console logs and errors to dev server terminal
- update rolldown to 1.0.0-rc.8
- export `Visitor` and `ESTree` from `rolldown/utils`
- update rolldown to 1.0.0-rc.6
- use util.inspect for CLI error display
- update rolldown to 1.0.0-rc.5
- update rolldown to 1.0.0-rc.4
- **wasm:** add SSR support for `.wasm?init`
- integrate devtools
- update rolldown to 1.0.0-rc.3
- **manifest:** add `assets` field for standalone CSS entry points
- update rolldown to 1.0.0-rc.2
- **bundled-dev:** support worker in initial bundle
- **dev:** detect port conflicts on wildcard hosts
- shortcuts case insensitive
- update rolldown to 1.0.0-rc.1
- warn if `envPrefix` contains spaces
- update rolldown to 1.0.0-beta.60
- update rolldown to 1.0.0-beta.59
- add `ignoreOutdatedRequests` option to `optimizeDeps`
- add ios to default esbuild targets
- update rolldown to 1.0.0-beta.58
- update rolldown to 1.0.0-beta.57
- **css:** support es2024 build target for lightningcss
- update rolldown to 1.0.0-beta.56
- introduce v2 native plugins and enable it by default
- **ssr:** avoid errors when rewriting already rewritten stacktrace
- update rolldown to 1.0.0-beta.55
- update rolldown to 1.0.0-beta.54
- add a warning that is output when a plugin sets esbuild related options
- highly experimental full bundle mode
- print esbuild options when both esbuild and oxc options are set
- update default browser target
- the epic `rolldown-vite` merge

### Bug Fixes

- **deps:** update all non-major dependencies
- use `watch.watcher` instead of `watch.notify`
- **css:** apply `server.origin` to public file URLs in CSS (fix [#18457](https://github.com/vitejs/vite/issues/18457))
- **deps:** update all non-major dependencies
- **dev:** disable extglobs for consistency
- **lib:** keep annotation comments for es output
- **optimizer:** avoid error happening with a package with asset entrypoint
- **ssr:** throw friendly error when calling `ssrLoadModule` with non-runnable ssr env
- **types:** remove extends ImportMeta from ModuleRunnerImportMeta
- **wasm:** reset assetUrlRE.lastIndex before .test() in SSR builds
- **deps:** update all non-major dependencies
- **optimizer:** avoid duplicate modules when `preserveSymlinks` is enabled
- **dev:** only treat EADDRINUSE as port conflict in wildcard pre-check
- **dev:** prevent concurrent server restarts
- **dev:** return "502 Bad Gateway" on proxy failures instead of 500
- clear tsconfig cache only when tsconfig.json is cached
- **deps:** update all non-major dependencies
- **lib:** CSS injection point error with nested name IIFE output
- **module-runner:** incorrect column with `sourcemapInterceptor: "prepareStackTrace"`
- **module-runner:** prevent crash on negative column in stacktrace
- rolldownOptions/rollupOptions merging at environment level
- **scanner:** respect tsconfig.json
- avoid registering customization hook for import meta resolver multiple times
- **config:** avoid watching rolldown runtime virtual module
- **deps:** update all non-major dependencies
- populate originalFileNames when resolving CSS asset paths
- **deps:** update all non-major dependencies
- disable `tsconfig` option when loading config
- **optimizer:** map relative `new URL` paths to correct relative file location
- avoid using deprecated `output.inlineDynamicImport` option
- use separate hook object for each environment
- **deps:** update all non-major dependencies
- **dev:** avoid event emitter leak caused by `server.listen` callback
- lazy hook filter should work
- **optimizer:** skip `rolldownCjsExternalPlugin` for `platform: neutral`
- **deps:** update all non-major dependencies
- **deps:** update esbuild peerDependency version
- **hmr:** trigger prune event when last import is removed
- **module-runner:** use `process.getBuiltinModule` instead of `import('node:module')`
- support .env file mounts (FIFOs)
- **css:** stylus Evaluator support
- **deps:** update all non-major dependencies
- **import-analysis:** avoid cjs interop for built browser external module
- **worker:** handle `new Worker(..., new URL(import.meta.url))` with trailing comma
- detect `import.meta.resolve` when formatted across multiple lines
- allow no-cors requests for non-script tag requests
- **deps:** update all non-major dependencies
- unreachable error when building with `experimental.bundledDev` is enabled
- **deps:** update all non-major dependencies
- don't strip base from imports
- allow exiting process before optimizer cleanup is done
- plugin shortcut support

### Performance Improvements

- **ssr:** skip circular import check for already-evaluated modules
- use tsconfig cache for oxc transform in dev

### Documentation

- bulk of typo fixes
- update `build.dynamicImportVarsOptions`
- clarify the pronunciation of `vite` in IPA symbols
- ensure https links

### Miscellaneous Chores

- **deps-dev:** bump rollup from 4.57.1 to 4.59.0
- **deps:** update dependency cac to v7
- **deps:** update dependency rolldown-plugin-dts to ^0.22.2
- **deps:** remove `fdir` and `@rollup/plugin-commonjs`
- **deps:** update dependency @rollup/plugin-alias to v6
- fix broken link for future deprecations
- update `customResolver` deprecation message to mention `enforce: 'pre'`
- update rolldown-plugin-dts to 0.22.1
- **deps:** update dependency rolldown-plugin-dts to ^0.21.8
- add missing versions to changelog
- **deps:** update rolldown-related dependencies
- **deps:** update rolldown-related dependencies
- fix typo in plugin.ts comment
- replace caniuse link for ES2024
- cleanup changelog
- **deps:** update rolldown-related dependencies
- fix spelling error

### Code Refactoring

- don't add `optimization.inlineConst: { mode: 'smart' }` as it's enabled by default
- enable some native plugins even with enable native plugin false
- avoid deprecated `legalComments` option
- use `ESTree` types from `rolldown/utils`
- deprecate `customResolver` in `resolve.alias`
- remove unnecessary `@rolldown/pluginutils`
- enable some native plugins even with enable native plugin false
- use `rolldown/utils`
- use internal devtools config
- use parseEnv
- **wasm:** remove native wasm helper plugin usage
- enable some native plugins even with enable native plugin false
- remove `experimental.enableNativePlugin: 'resolver'`
- use `import.meta.dirname` everywhere
- **optimizer:** simplify `rolldownCjsExternalPlugin`
- remove `import.meta.hot.accept` resolution fallback
- **optimizer:** remove dead code

### Tests

- **ssr:** incorrect `handleInvoke` was called in server-worker-runner.invoke test
- add more type tests for `defineConfig`
- test case for catching invalid package resolution error
- **bundled-dev:** add worker test cases

### Beta Changelogs

#### [8.0.0-beta.18](https://github.com/vitejs/vite/compare/v8.0.0-beta.17...v8.0.0-beta.18) (2026-03-09)

See [8.0.0-beta.18 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.18/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.17](https://github.com/vitejs/vite/compare/v8.0.0-beta.16...v8.0.0-beta.17) (2026-03-09)

See [8.0.0-beta.17 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.17/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.16](https://github.com/vitejs/vite/compare/v8.0.0-beta.15...v8.0.0-beta.16) (2026-02-27)

See [8.0.0-beta.16 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.16/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.15](https://github.com/vitejs/vite/compare/v8.0.0-beta.14...v8.0.0-beta.15) (2026-02-19)

See [8.0.0-beta.15 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.15/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.14](https://github.com/vitejs/vite/compare/v8.0.0-beta.13...v8.0.0-beta.14) (2026-02-12)

See [8.0.0-beta.14 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.14/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.13](https://github.com/vitejs/vite/compare/v8.0.0-beta.12...v8.0.0-beta.13) (2026-02-05)

See [8.0.0-beta.13 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.13/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.12](https://github.com/vitejs/vite/compare/v8.0.0-beta.11...v8.0.0-beta.12) (2026-02-03)

See [8.0.0-beta.12 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.12/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.11](https://github.com/vitejs/vite/compare/v8.0.0-beta.10...v8.0.0-beta.11) (2026-01-29)

See [8.0.0-beta.11 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.11/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.10](https://github.com/vitejs/vite/compare/v8.0.0-beta.9...v8.0.0-beta.10) (2026-01-24)

See [8.0.0-beta.10 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.10/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.9](https://github.com/vitejs/vite/compare/v8.0.0-beta.8...v8.0.0-beta.9) (2026-01-22)

See [8.0.0-beta.9 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.9/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.8](https://github.com/vitejs/vite/compare/v8.0.0-beta.7...v8.0.0-beta.8) (2026-01-15)

See [8.0.0-beta.8 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.8/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.7](https://github.com/vitejs/vite/compare/v8.0.0-beta.6...v8.0.0-beta.7) (2026-01-08)

See [8.0.0-beta.7 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.7/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.6](https://github.com/vitejs/vite/compare/v8.0.0-beta.5...v8.0.0-beta.6) (2026-01-07)

See [8.0.0-beta.6 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.6/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.5](https://github.com/vitejs/vite/compare/v8.0.0-beta.4...v8.0.0-beta.5) (2025-12-25)

See [8.0.0-beta.5 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.5/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.4](https://github.com/vitejs/vite/compare/v8.0.0-beta.3...v8.0.0-beta.4) (2025-12-22)

See [8.0.0-beta.4 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.4/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.3](https://github.com/vitejs/vite/compare/v8.0.0-beta.2...v8.0.0-beta.3) (2025-12-18)

See [8.0.0-beta.3 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.3/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.2](https://github.com/vitejs/vite/compare/v8.0.0-beta.1...v8.0.0-beta.2) (2025-12-12)

See [8.0.0-beta.2 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.2/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.1](https://github.com/vitejs/vite/compare/v8.0.0-beta.0...v8.0.0-beta.1) (2025-12-08)

See [8.0.0-beta.1 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.1/packages/vite/CHANGELOG.md)

#### [8.0.0-beta.0](https://github.com/vitejs/vite/compare/v7.2.4...v8.0.0-beta.0) (2025-12-03)

See [8.0.0-beta.0 changelog](https://github.com/vitejs/vite/blob/v8.0.0-beta.0/packages/vite/CHANGELOG.md)

### Rolldown-Vite changelogs

See [rolldown-vite changelog](https://github.com/vitejs/rolldown-vite/blob/v7.2.10/packages/vite/CHANGELOG.md)
