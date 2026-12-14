# U.S. Web Design System (USWDS) 3.14.0

USWDS is the design system for U.S. federal government websites: framework-independent
HTML components, CSS utility classes, design tokens and Sass settings, plus design,
accessibility and content guidance. This set documents **release 3.14.0** of the
`@uswds/uswds` npm package (GitHub release `v3.14.0`, 2026-08-18). It is a
2026-11-15 snapshot of the official site, designsystem.digital.gov, crawled from the
rendered pages. The site is built from `uswds/uswds-site` `main` (commit `af13d80`),
which pins `@uswds/uswds` 3.14.0. The rendered pages already include the guidance
include files, `_data` YAML (settings, accessibility tests, changelogs, tokens) and
component markup that the Jekyll build assembles. GitHub release notes for every 3.x
release are included too. Licence: public domain (U.S. Government work) plus CC0 1.0.

## Layout

Each page is `content/<site path>/index.md`, mirroring the site's URLs
(`/components/button/` → `content/components/button/index.md`). Front matter records
the source URL.

| Folder | What it holds |
|---|---|
| `components/<name>/` | One page per component: example markup (```html blocks), Guidance (when to use, when to consider something else, usability, accessibility, "Using the … component"), Sass settings table, variants table, accessibility test status, package name, and a "Latest updates" changelog table (date, release, change). Components with variants (button group, banner, header, language selector…) have one section per variant. |
| `components/<name>/accessibility-tests/` | Manual WCAG 2.1 AA test checklist for that component, with USWDS test status per criterion. |
| `components/overview`, `packages`, `status`, `lifecycle` | Component list, Sass packages (`uswds-core`, `usa-*`, bundles), lifecycle status table, lifecycle phases. |
| `utilities/` | CSS utility classes (margin and padding, layout grid, flex, display, color, text styles, etc.), with values, responsive/state variants and settings. |
| `design-tokens/` | Token vocabulary: `color/` (system, theme, state tokens, palette adjustments), `typesetting/` (font family, size, weight, line height, letterspacing, measure), spacing units, shadow, opacity, order, flex, z-index. |
| `documentation/` | Developer docs (`developers/`), getting started for developers (phases one-three, resources) and designers, the full Sass settings reference (`settings/`), migration guides (`migration/` = 2.x→3.0, `migration-v2/`), code guidelines, accessibility, implementations, showcase, sample contract language. |
| `patterns/` | Multi-component patterns: complete a complex form, create a user profile (name, address, date of birth, SSN, race and ethnicity…), select a language. |
| `templates/` | Page templates (landing, documentation, authentication pages, form templates, 404) with full markup. |
| `performance/` | Performance guidance (why, what, how, HTTP/2, research, glossary). |
| `website-standards/`, `design-principles/`, `maturity-model/`, `how-to-use-uswds/`, `about/`, `next/`, `security_updates/` | Policy and program pages. |
| `release-notes/` | `v3.0.0.md` … `v3.14.0.md` from GitHub releases; `blog/introducing-uswds-3-0.md`. |

## Where to look for…

| Task | File |
|---|---|
| Install USWDS with npm | `documentation/getting-started/developers/phase-one-install/index.md` (`npm install @uswds/uswds --save-exact`), also `documentation/developers/index.md` |
| Compile Sass, copy assets (`@uswds/compile`, `npx gulp init`, `npx gulp compile`, `paths.*`) | `documentation/getting-started/developers/phase-two-compile/index.md` |
| Theme a project (`_uswds-theme.scss`, `npx gulp watch`) | `documentation/getting-started/developers/phase-three-customize/index.md` |
| Every `$theme-*` setting, its default and type | `documentation/settings/index.md` (`@use "uswds-core" with (...)`) |
| Which JS files to load (`uswds.min.js`, `uswds-init.min.js`), JS customization, browser support, CSS architecture | `documentation/developers/index.md` |
| Markup and classes for a component | `components/<name>/index.md` (```html blocks, variants table) |
| Accessibility testing a component | `components/<name>/accessibility-tests/index.md`; general guidance in `documentation/accessibility/index.md` |
| Import only some components (packages) | `components/packages/index.md` |
| Released / deprecated components | `components/status/index.md`, `components/lifecycle/index.md` |
| Color tokens and hex values | `design-tokens/color/system-tokens/index.md`, `theme-tokens/index.md`, `state-tokens/index.md` |
| Spacing (`units()` function, spacing tokens) | `design-tokens/spacing-units/index.md` |
| Utility class names (e.g. `padding-y-2`, `tablet:grid-col`) | `utilities/<module>/index.md`; grid in `utilities/layout-grid/index.md` |
| Upgrading from USWDS 2 | `documentation/migration/index.md` |
| What changed in a release | `release-notes/v3.X.Y.md`; per-component changes in each component page's "Latest updates" table |
| Form patterns (address, name, SSN, date of birth) | `patterns/create-a-user-profile/*/index.md`, `templates/form-templates/*/index.md` |
| Federal website requirements | `website-standards/index.md` |

## Version notes (3.14.0)

From `release-notes/v3.14.0.md` and component changelogs:

- **Accordion** (breaking default): new `$theme-accordion-icon-position` setting, default
  `"start"` (left-aligned icon); set `"end"` for the old placement, or use the
  `usa-accordion--icon-start` / `usa-accordion--icon-end` modifiers per accordion.
- **Breadcrumb** (breaking): breadcrumbs now wrap by default; truncation is opt-in with
  `usa-breadcrumb--truncate`.
- **Range slider**: new visible `usa-hint` above the slider (markup change); thicker border.
- **Memorable date**: each field now has its own `aria-describedby` hint (markup change).
- **Modal**: focus on open now goes to the first enabled footer button; fixed content read twice.
- **File input**: coarse-pointer devices show "Choose from folder" only; error border uses `error-dark`.
- **Footer**: `data-tag` restricted to heading elements (XSS fix).
- **Date picker**: `aria-current="date"` on today's date.
- Alert guidance: headings should start with the alert type.
- Earlier 3.x: 3.13.0 added a Web Component variant of banner (`<usa-banner>`, see
  `components/banner/index.md` and `paths.dist.components` in phase two) and made
  animations respect reduced-motion preferences. IE11 is unsupported since 3.0.0; the
  remaining IE11 polyfills were removed in 3.10.0 (`documentation/developers/index.md`).

## Search tips

- Component CSS classes and package names use the `usa-` prefix (`usa-button`,
  `usa-button--outline`); BEM-style modifiers use `--`, elements `__`.
- Sass settings start with `$theme-` (`$theme-color-primary-family`,
  `$theme-button-border-radius`); `uswds-core` holds all functions, mixins and tokens.
- Tokens are quoted strings in Sass (`'primary'`, `'blue-60v'`, `'red-cool-50'`);
  `v` suffix = vivid grade. Spacing uses `units()`.
- Responsive utility prefixes are breakpoint names (`mobile-lg:`, `tablet:`, `desktop:`).
- "Packages" means Sass entry points you `@forward`, not npm packages.
- Each component page has a "Latest updates" table; search a version number
  (`3.14.0`) plus a component name to find what changed.
