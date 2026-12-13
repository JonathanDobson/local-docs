# local-docs

An offline library of official documentation — libraries, packages, products and
APIs — stored by name and version, so Claude agents can look things up in the
exact docs for the version you use instead of relying on memory.

**New to the vocabulary? Read [GLOSSARY.md](GLOSSARY.md).** Catalogue of what's
here: **[INDEX.md](INDEX.md)**.

## Using it

In any Claude Code session, in any project:

| You say | What happens |
|---|---|
| "ingest the gitea 28 or later documentation into the docs library" | The `docs-library-ingest` skill works out the exact release, finds the official docs source, downloads and cleans it, writes a manifest and overview, and updates `INDEX.md`. |
| "refresh the zod docs in the docs library" | Same, replacing that version's copy. |
| "check the docs library for how Gitea Actions runners register" | The `docs-library` skill finds the right docs set and version, searches it, and cites the files it used. |

Whether this library is the default docs source depends on the machine. Where the
separate `local-docs` skill is installed (a weekly-synced mirror of each project's
latest docs, in `~/.mavis/docs.local`), ordinary "current API" lookups go to that
mirror, and Claude uses this library when you ask for it by name or when a task
needs the docs for one specific release. Without the mirror, this library is the
default for any tool listed in [INDEX.md](INDEX.md). The skills and MCP server are
named `docs-library` so they never collide with the mirror's `local-docs`; on a
machine without the mirror the server may be registered as `local-docs` instead,
and the skills work with either name.

## Searching

Every docs set is indexed for **hybrid search** — keyword (BM25) and meaning
(embeddings from a local Ollama model), stored in Milvus Lite — so agents can ask
plain questions *or* look up exact identifiers. Agents use it through the
`docs-library` MCP server (`docs_search`, `docs_read`, `docs_list`); people can use
the command line:

```bash
.venv/bin/python -m search search "how do I stop people signing up" -l gitea
```

Or search in a browser — start the page in the background, then open http://127.0.0.1:7710:

```bash
tools/web.sh start      # also: stop, restart, status; PORT=8000 for another port
```

(`.venv/bin/python -m search web` runs it in the foreground instead.)

Details, model choice and test results: [search/README.md](search/README.md).

## How docs get in

The ingest skill tries sources in this order and records which it used:

1. Markdown docs in the project's git repo at the release tag/branch (`tools/git_docs.sh`)
2. An `llms-full.txt` file published by the docs site, or the Markdown version of
   every page when the site publishes one (`tools/fetch_md_pages.py`)
3. Docs bundled inside the released package
4. A polite crawl of the versioned docs website, converted to Markdown (`tools/crawl.py`)
5. For APIs, also the OpenAPI/Swagger spec, plus generated per-endpoint pages (`tools/openapi2md.py`);
   for AWS services, the Smithy API model, with one page per operation (`tools/smithy2md.py`);
   for Stripe, its OpenAPI spec, with one page per resource (`tools/stripe_openapi2md.py`);
   for ReadMe-built sites that embed an OpenAPI snippet in each API page, field tables rendered from it (`tools/embedded_openapi2md.py`);
   for the Chrome DevTools Protocol, its protocol JSON, with one page per domain (`tools/cdp2md.py`),
   or, for one exact Chrome release, its PDL definition files (`tools/pdl2md.py`);
   for Chrome's command-line switches, the Chromium `*_switches` source files (`tools/switches2md.py`)

`tools/finalize.py` validates each set, writes its `TOC.md`, and rebuilds `INDEX.md`.

Docs whose licence doesn't allow republishing can be kept on one machine only:
`"local_only": true` in the manifest and the folder in `.gitignore`. Such sets are
searchable locally and listed in the git-ignored `INDEX.local.md`, never in `INDEX.md`.

## Setup (already done on this machine)

```bash
tools/setup.sh          # Python virtualenv for crawl.py / openapi2md.py
tools/install-skills.sh # link the two skills into ~/.claude/skills
.venv/bin/python -m search index   # build the search index (Ollama must be running)
claude mcp add --scope user docs-library -- ~/local-docs/tools/docs-mcp.sh
```

## Layout

See [CLAUDE.md](CLAUDE.md#layout).

## Licence

This project's own code and docs are [MIT](LICENSE). Everything under
`libraries/` is third-party documentation redistributed under its own licence —
see each docs set's `manifest.json` and [NOTICE](NOTICE) — and belongs to its authors.
