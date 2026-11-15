# Express 5 (5.x line, release 5.3.0)

Express is the minimal web framework for Node.js. This set holds the official
English documentation for the **5.x** line from expressjs.com (the Astro site's
MDX source in `expressjs/expressjs.com`, `main` at commit `2cbcce8`), matched to
the latest stable npm release **5.3.0**, plus the 5.x section of Express's
`History.md` at tag `v5.3.0`, GitHub release notes v5.0.0–v5.3.0 and the v5.0 /
v5.1 announcement posts. 4.x and 3.x docs and translations are not included.

## Layout

| Folder | What it holds |
|---|---|
| `content/starter/` | Getting started: installing (incl. TypeScript setup), hello world, generator, basic routing, static files, examples, FAQ |
| `content/guide/` | Routing, writing and using middleware, error handling, template engines, debugging, behind proxies, overriding the Express API, database integration, **migrating to Express 5** (`migrating-5.mdx`) |
| `content/advanced/` | Security and performance best practices, health checks and graceful shutdown, security updates (CVE list), developing template engines |
| `content/api-reference/` | The 5.x API reference: `index.mdx` (overview), `express.mdx` (`express()`, `express.json/raw/text/urlencoded/static/Router`), `application.mdx` (`app.*`, app settings table), `request.mdx` (`req.*`), `response.mdx` (`res.*`), `router.mdx` (`router.*`) |
| `content/resources/` | Glossary, utility modules, community, contributing; `middleware/` = READMEs of the official middleware (body-parser, compression, cookie-parser, cookie-session, cors, errorhandler, method-override, morgan, multer, response-time, serve-favicon, serve-index, serve-static, session (express-session), timeout (connect-timeout), vhost) |
| `content/support.mdx` | Version support table (v5.x needs Node.js 18+, both v5 and v4 supported) |
| `content/release-notes/` | `History.md` (5.0.0-alpha.1 → 5.3.0), `releases/v5.*.md` (GitHub release notes), `blog/` (v5.0 and v5.1 announcements) |

## Where to look for…

- **Install / TypeScript setup** → `starter/installing.mdx`
- **Route paths, parameters, `app.route()`, `express.Router`** → `guide/routing.mdx`, `api-reference/router.mdx`
- **Writing middleware / middleware order** → `guide/writing-middleware.mdx`, `guide/using-middleware.mdx`
- **Error handlers, async errors, `next(err)`** → `guide/error-handling.mdx`
- **Body parsing (`express.json()`, `express.urlencoded()`) and `express.static()` options** → `api-reference/express.mdx`
- **App settings (`trust proxy`, `query parser`, `etag`, `view engine`, `env`…)** → `api-reference/application.mdx` (`app.set()`), `guide/behind-proxies.mdx`
- **`req.params`, `req.query`, `req.body`, `req.ip`, `req.fresh`** → `api-reference/request.mdx`
- **`res.send/json/redirect/sendFile/download/cookie`** → `api-reference/response.mdx`
- **Upgrading from 4.x (removed/changed APIs, codemods)** → `guide/migrating-5.mdx`
- **Security hardening (Helmet, cookies, brute-force protection)** → `advanced/best-practice-security.mdx`; CVEs → `advanced/security-updates.mdx`
- **Production performance (`NODE_ENV=production`, compression, clustering)** → `advanced/best-practice-performance.mdx`
- **Graceful shutdown / health checks** → `advanced/healthcheck-graceful-shutdown.mdx`
- **Debug logging** → `guide/debugging.mdx` (`DEBUG=express:*,router,router:*`)
- **Sessions, CORS, cookies, logging, uploads** → `resources/middleware/{session,cors,cookie-parser,morgan,multer}.mdx`
- **What changed in a 5.x release** → `release-notes/History.md`, `release-notes/releases/`

## Version notes

- Express 5 requires **Node.js 18 or higher** (`api-reference/index.mdx`, `support.mdx`).
- Route matching uses **path-to-regexp v8**: wildcards must be named (`/*splat`, `/{*splat}`), optional segments use braces; wildcard params are arrays and unmatched params are omitted from `req.params` (`guide/migrating-5.mdx`, `guide/routing.mdx`).
- Rejected promises from async middleware/handlers are passed to the error handler automatically.
- Removed in 5: `app.del()`, `req.param(name)`, `res.sendfile()`, `res.json(obj, status)`/`res.send(body, status)` signatures, `res.redirect('back')`, `express.static.mime`, pluralised `req.acceptsCharset` etc.
- Changed in 5: `req.body` is `undefined` until parsed; `req.query` is a getter and the default `query parser` is `"simple"` (was `"extended"`); `req.host` keeps the port; `express.urlencoded` `extended` defaults to `false`; `express.static` `dotfiles` defaults to `"ignore"`; `app.router` returns as a reference to the base router.
- Codemods: `npx codemod@latest @expressjs/v5-migration-recipe`.
- 5.3.0: `app.query()` / `router.query()` for HTTP `QUERY` (runtime-gated: Node.js `>=20.19.3 <21 || >=22.2.0`); `req.fresh` covers QUERY; `res.send()` no longer adds `Content-Length` when `Transfer-Encoding` is set; `Content-Disposition` filenames that are valid tokens are no longer quoted; invalid body-parser `limit` now throws; several dependency CVE fixes.

## Search tips

- Code samples appear three times (`cjs`, `mjs`, `ts` fenced blocks); search the plain API name (`res.sendFile`, `app.set`).
- Option tables are written as `<Param name="…" type="…" default="…">` components — grep `name="trust proxy"` style to find an option's default.
- Site links like `/api/application/#appquery` or `/guide/migrating-5` map to `content/api-reference/application.mdx` and `content/guide/migrating-5.mdx`.
- `express-session` lives in `resources/middleware/session.mdx`, `connect-timeout` in `timeout.mdx`.
