# local-docs search engine

Hybrid search over every docs set in `libraries/`: **keyword (BM25)** and
**meaning (embeddings)** run together and are merged with **RRF (Reciprocal Rank
Fusion)**. Terms are explained in [../GLOSSARY.md](../GLOSSARY.md).

- **Store:** Milvus Lite 3.2.2 (pure Python, no Docker), running as one local
  server on `127.0.0.1:19541`, data in `.search/milvus/`.
- **Embeddings:** a local Ollama model — chosen by testing, see [Model choice](#model-choice).
- **Interfaces:** the `docs-library` MCP server for agents (`docs_search`,
  `docs_read`, `docs_list`), a search page for people
  (`python -m search web` → http://127.0.0.1:7710), and a command line.

## Commands

Run from `~/local-docs`:

```bash
.venv/bin/python -m search up                       # start the Milvus Lite server (auto-started when needed)
.venv/bin/python -m search index                    # index new/changed files in every docs set
.venv/bin/python -m search index gitea/28           # just one docs set
.venv/bin/python -m search index --repair gitea     # once per library, for indexes made before 2026-12-24 (see below)
.venv/bin/python -m search search "question" -l gitea -k 5
.venv/bin/python -m search stats                    # collections and chunk counts
.venv/bin/python -m search eval                     # score against eval/questions.yaml
.venv/bin/python -m search eval-compare shared.json perlib.json   # pass/fail report on two eval files (see Layouts)
.venv/bin/python -m search split [slug]             # per-library layout: copy libraries out of the shared collection
.venv/bin/python -m search web                      # search page at http://127.0.0.1:7710 (foreground)
tools/web.sh start|stop|restart|status              # same page in the background (PID, log in .search/)
.venv/bin/python -m search down                     # stop the server
```

Indexes made before 2026-12-24 kept only one passage of any very long line (a wide table
row, minified text). `--repair` re-indexes just the pages with such lines, adding what was
missing; running it again is harmless.

The search page ([web.py](web.py), [web.html](web.html)) has a library filter,
hybrid / meaning / keyword modes, highlighted matches, and an "Open in file" view
that jumps to the matching lines. Markdown files open **formatted** (headings,
tables, code, callouts, working links between docs) with the matching section
highlighted; a toggle switches to the raw source with line numbers. Rendering
uses vendored copies of marked and DOMPurify ([static/](static/README.md)), so it
works offline, and every page is sanitized because the docs are downloaded
content. Remote images are shown as their caption text and never fetched. Links in
docs are written for the publishing website (`/reference/react/useState`,
`install.html`, `../config`), so the page asks the server (`POST /api/resolve`,
[links.py](links.py)) which stored file each one means: it tries the path as written,
with doc extensions and index pages, from the docs root, after dropping site
prefixes such as `/en-US/docs/`, against `permalink:`/`slug:` front matter, and
finally a same-named file if only one fits. Links to pages that were never
downloaded show as dotted "dead" links. Searches are in the URL, so they can be
bookmarked. It listens on 127.0.0.1 only and refuses requests for other host
names or for files outside `libraries/`.

Register the MCP server once per machine:

```bash
claude mcp add --scope user docs-library -- ~/local-docs/tools/docs-mcp.sh
```

## Layouts

`search/settings.json` has a `layout` setting (env override `LOCALDOCS_LAYOUT`):

- **`shared`** (default): one Milvus Lite server on `127.0.0.1:19541` holds every library,
  as described above. It needs 4.3–7.3 GB of RAM (measured 2026-12-12).
- **`per-library`**: one Milvus Lite server per library, started on demand when a search or
  index run needs it and stopped when idle. Memory follows the libraries in use.

Related settings (per-library layout only):

| Setting | Default | Meaning |
|---|---|---|
| `idle_minutes` (env `LOCALDOCS_IDLE_MINUTES`) | 15 | a library's server stops after this long unused |
| `max_servers` | 3 | most library servers running at once; the least recently used is stopped to make room |
| `index_overrides` | `{}` | library → index type, e.g. `{"entra": "HNSW_SQ"}` |

**Data layout.** Each library lives in `.search/libs/<slug>/`: `milvus/` (its Milvus Lite
data dir, all its versions), `server.json` (pid and port while running), `last_used` (touched
on every search; its mtime drives idle shutdown), `state.json` (the indexer's file → hash
state), `meta.json`, `start.lock` (held while a server starts), and the logs
`milvus-lite.log` and `supervisor.log`. `.search/libs/ports.lock` serializes port picking.
`.search/milvus/` (the shared index) is left untouched.

**Supervisor.** `python -m search lib-server <slug>` picks a free port in 19600–19699,
starts `milvus-lite server` on `127.0.0.1` as its child, loads the collection, writes
`server.json`, and checks `last_used` every 30 s; after `idle_minutes` it stops the child
and exits. Clients start it on demand (two clients asking at once start one server;
start timeout 120 s). Milvus Lite must be stopped with SIGINT: SIGTERM can truncate its
index files. `search down` stops each library server by signalling its supervisor, which
stops its Milvus Lite with SIGINT; the shared server is stopped with SIGINT directly.

**Searching.** The library must be named: `-l <slug>` on the CLI, `library` in the MCP tool
(without it `docs_search` replies "Name a library: call docs_list and pass its slug as
`library`." and starts nothing), and the library menu on the search page, which has no
"All libraries" in this layout. The first search in a library waits for its server; the MCP
reply ends with `(loaded <slug> in N s)` when it started one, and the search page shows a
loading bar. `search stats` lists each library with its chunk count and whether its server
is running. `search index <slug>[/version]` writes to that library's server; `search
index` with no selector goes through libraries one by one.

**Migrating.** `python -m search split [slug]` copies rows from the shared collection into
each library's own collection (the shared server must be running; no re-embedding; a
library whose row count already matches is skipped). To check quality, run
`python -m search eval --scoped` in each layout (per-library layout requires `--scoped`
and writes a `_perlib` file), then
`python -m search eval-compare <shared.json> <perlib.json>` for a pass/fail report.
Pass mark: over the 60 questions in hybrid mode, per-library within one question of shared
at each of r@1, r@5 and r@10, and MRR within 0.01.

**Switching back** is an emergency fallback, not a live mirror: in per-library layout the
indexer writes only to library servers, so the shared index falls behind. Set `layout` to
`shared`, restart the search page and Claude sessions (they read settings once), then run
`search index`, which re-embeds only files changed since. Comparing embedding models
(`LOCALDOCS_MODEL`, `bakeoff.sh`, unscoped `eval`) works only in the shared layout.

**Memory by libraries open** (measured on 2026-12-12 in a spike, 347,107 chunks in 36
libraries; the shared server for comparison: 4.7 GB steady, 8.7 GB peak):

| Libraries open | RAM (Milvus) |
|---|---|
| none (idle) | 0 |
| one small library (gitea, nextjs) | ~0.2–0.5 GB |
| one mid library (milvus, 8.8k chunks) | ~0.5–0.8 GB |
| entra (58k chunks) | ~1.4–1.7 GB, peak 2.25 GB |
| cap of 3, worst case (entra, twilio-guides, terraform-provider-aws) | ~4–5 GB |

**Phase 1 measurements** (2026-12-12, after `split` of the live index: 36 libraries,
347,107 chunks, about 14 minutes):

| Library | Chunks | Start + load | RAM after 10 searches | Search (per-library) | Search (shared) |
|---|---|---|---|---|---|
| gitea | 1.8k | 1.0 s | 321 MB | 49 ms | 973 ms |
| milvus | 8.8k | 1.0 s | 610 MB | 91 ms | 1,017 ms |
| entra | 58k | 1.9 s | 2.2 GB | 405 ms | 1,213 ms |

Search times exclude the query embedding. Quality (60 questions scoped to their library,
hybrid, shared → per-library): r@1 41 → 40, r@5 54 → 55, r@10 56 → 57, MRR 0.790 → 0.782;
`eval-compare` reports PASS. Details in the
[design doc](../docs/superpowers/specs/2026-12-12-per-library-milvus-design.md).

## How it works

| Stage | What happens | Code |
|---|---|---|
| Chunk | Markdown split at headings (levels 1–4); each chunk carries its heading path. Long sections are packed from whole paragraphs, lists, code blocks and tables (~2,400 characters max). A code block too long for one chunk is closed at the cut and reopened, with its language, in the next; code fences nest as in CommonMark (a ```` block can hold ``` examples). One chunk per API endpoint. | [chunker.py](chunker.py) |
| Embed | Ollama `/api/embed`, with the query/document wording each model was trained on. | [embed.py](embed.py), [config.py](config.py) |
| Store | One row per chunk: library (partition key), version, path, lines, heading path, text, a dense vector, and a BM25 sparse vector built by Milvus from a keyword field (heading path + text + split identifiers, so `DISABLE_REGISTRATION` also matches "disable registration"). | [store.py](store.py) |
| Index | Re-embeds only files whose content hash changed; deletes chunks of removed files. | [indexer.py](indexer.py) |
| Search | Top 50 from each of BM25 and the dense index, filtered by library/version (a version like `16` or `16.4` also matches a folder named `16.4.5`) and optionally doc type, merged by weighted RRF chosen by the query's shape (see [Hybrid fusion](#hybrid-fusion)). API reference results are then scaled by `api_weight` (0.6) unless the question looks like an API question. | [store.py](store.py) |
| Tidy | Each hit gets its meaning-similarity to the query (cosine, from its stored vector) and a confidence label; near-identical hits are collapsed into one. See [Results for agents](#results-for-agents). | [store.py](store.py) |
| Show | Hits are cut at a clean break (never inside a code block) with the line range still to read, and show the upstream ref and commit from the manifest. | [present.py](present.py), [config.py](config.py) |

Compared with a typical codebase semantic search: no syntax-tree (AST) code
splitting and no file watcher (docs only change when ingested), and keyword search
is added, which matters for docs because so many questions are exact identifiers.

## Doc types and API weighting

Every chunk is a **guide**, **API reference** or **release notes** page, worked
out from its path (no extra field, no re-embedding): `api/` or `api-reference/`
folders are API reference; `release-notes/`, `release_notes*` or `changelog*` are
release notes; everything else is a guide. The ingest skill files docs to match.

API reference pages are numerous and short (Gitea: 776 of 1,839 chunks are
endpoints or data models), so they crowd results for plain questions. Search
therefore multiplies API scores by `api_weight` in `settings.json` — unless the
question mentions an API, endpoint, HTTP verb, function call or CamelCase
identifier, or a doc type filter is set. Everywhere you search, you can also
filter to one type (`-t` on the CLI, `doc_type` in the MCP tool, the "All pages"
menu on the search page).

Measured on Gitea's 30 test questions with qwen3-embedding:0.6b: top-1 hits
0.70 → 0.73 and MRR 0.831 → 0.853 at any weight from 0.8 down to 0.25, with no
API question getting worse; 0.6 is used. To be re-checked on the full corpus.

## Hybrid fusion

Hybrid search runs the meaning (dense) and keyword (BM25) searches separately, 50
candidates each, and merges them in [store.py](store.py) with **weighted RRF**: a
chunk scores `dense_weight / (k + its meaning rank) + 1 / (k + its keyword rank)`.
Milvus's own RRF ranker has no per-list weights, so the merge is done in Python.
The mix depends on the query's shape:

| Query | Example | k | Meaning weight | Setting |
|---|---|---|---|---|
| Identifier: ≤ 3 words containing `_`, `.`, camelCase or ALL_CAPS | `norm_score`, `mmap.enabled` | 60 | 1 (equal) | `ident_rrf_k` |
| Anything else (a sentence) | "how do I stop people registering?" | 10 | 1.5 | `rrf_k`, `dense_weight` |

**Why.** Equal-weight RRF at k=60 (the previous setup) let keyword matches on common
words push down the right page for sentence questions: on the full corpus,
embeddinggemma's meaning-only search (MRR 0.801) beat hybrid (0.733). But meaning-only
search fails on bare identifiers. Of 20 real ones (`norm_score`, `bm25_k1`,
`GITEA__database__DB_TYPE`…), it missed 2 entirely and ranked another 6th, while
keyword search and hybrid put every one first.

**Measured** (60 questions, full corpus, `api_weight` 0.6, sweep of k ∈ {5…100} and
meaning weight ∈ {1…4} on all three models; k=10 × 1.5 was the one setting better
than the old hybrid on every model):

| Hybrid MRR | embeddinggemma | embeddinggemma-2 | qwen3-embedding:0.6b |
|---|---|---|---|
| Before: Milvus RRF, k=60, equal | 0.733 | 0.721 | 0.711 |
| **Adaptive weighted RRF** | **0.778** | **0.749** | **0.726** |
| Scoped to the question's library | 0.775 | 0.758 | 0.721 |
| Meaning only, for comparison | 0.801 | 0.725 | 0.672 |

Bare identifiers stay at 1.000 (each found first). The best setting for
embeddinggemma alone (k=5 × 2: 0.785) was worse than the old hybrid on
embeddinggemma-2, so the robust one is used. Milvus's `WeightedRanker` was not used:
it rescales raw scores with arctan, and Milvus Lite returns negative BM25 scores.

## Results for agents

Ideas adopted from the MiniMax (Mavis) local-docs search, each checked against the
question set (embeddinggemma, all 60 questions):

- **Confidence labels.** Each hit is **strong** (similarity ≥ `sure_sim`, 0.60),
  **weak** (< `weak_sim`, 0.40) or **related**, and a weak top hit gets a "No confident
  match" notice. Calibration: no test question's correct page scored below 0.426,
  while 7 of 15 off-topic questions (sourdough bread, Excel, the capital of Australia…)
  topped out below 0.40. The off-topic questions that scored ≥ 0.60 had a genuinely
  relevant page (Milvus's Kubernetes HPA guide). Thresholds apply only to the model
  in `settings.json`; for any other model the labels are off.
- **Near-duplicate collapse.** Hits whose vectors are ≥ `dup_sim` (0.97) similar and
  that mention the same numbers (link addresses aside) are shown once, listing the other
  files ("nearly the same text also in"). The number check keeps pages such as "Upgrade
  to 7.0" and "Upgrade to 8.0" apart. Next.js has many App
  Router / Pages Router twins. No loss (hybrid MRR 0.733 → 0.734, dense 0.801
  unchanged; a collapsed file still counts as found); the freed slots go to other pages.
- **Clean cuts and provenance.** Long hits end at a code-block, paragraph or sentence
  boundary with the lines still to read (a long code block at the top of a hit is cut
  at a line and closed, rather than dropped); each hit shows `<ref> @<commit>` for citing.
- **Mode guidance**, from the by-kind scores (with [adaptive fusion](#hybrid-fusion)):
  dense still edges hybrid on how-to (MRR 0.745 vs 0.690), API (0.833 vs 0.778) and
  identifier *sentences* (0.944 vs 0.833); hybrid wins on concepts (0.911 vs 0.798);
  BM25 alone is weakest for every kind. Each kind has only 9–17 questions. The MCP
  tool and the lookup skill say to retry with `dense` when hybrid misses on a
  sentence-style question, and never to use `dense` for a bare identifier.
- **Identifier hits aren't labelled weak.** A bare identifier has little meaning to
  embed (`norm_score` scores 0.36 against the page that defines it), so for an
  identifier-shaped query, a hit containing it word for word is labelled strong.
- **Page-intro demotion: tested, not adopted.** Mavis lowers the score of a page's
  intro chunk (the text before its first heading). Here it hurt: hybrid MRR 0.734 →
  0.724 at `intro_weight` 0.9 and 0.719 at 0.7. Our intro chunks carry the page title,
  which is often exactly what the question asks about. `intro_weight` stays 1.0 (off);
  the setting remains for retesting with another model.
Not adopted: an LLM reranker and LLM-written answers (Mavis's own notes record its
small reranker saying "yes" to ~80% of documents and causing misses; a coding agent
writes better answers from the chunks itself), and per-package auto-narrowing (only
worth it with dozens of docs sets).

## Model choice

**Status (2026-11-09): comparison complete** (four small models, both phases, all at
`api_weight` 0.6). The default in `settings.json` is now **`embeddinggemma`**
(was `qwen3-embedding:0.6b`), chosen from these results. Rerun with
`search/eval/bakeoff.sh` (`BAKEOFF_BIG= search/eval/bakeoff.sh` skips the 4B model),
summarise with `.venv/bin/python -m search.eval.report` (results land in
`.search/eval/`, which is not committed, so the numbers are recorded here).

Scores are MRR (mean reciprocal rank: 1.0 means the right page is always first)
and r@k (share of questions whose right page is in the top k). Phase-2 scores were
measured on both a GTX 1650 PC and an M1 Pro Mac: embeddinggemma matched to within
0.001 and qwen3-embedding:0.6b to within 0.005, but embeddinggemma-2 scored about
0.015–0.02 lower on the Mac. Treat MRR differences under ~0.02 as noise. The tables
show the Mac run.

### Phase 1 — Gitea only (1,839 chunks, 30 questions)

| Model | Hybrid MRR | Hybrid r@1 | Dense MRR | Index time, GTX 1650 | Index time, M1 Pro ¹ |
|---|---|---|---|---|---|
| qwen3-embedding:4b ² | **0.894** | 0.80 | 0.875 | ~44 min (spills to CPU) | not run |
| embeddinggemma | 0.883 | 0.77 | **0.903** | 2 min | 15 min |
| embeddinggemma-2 | 0.872 | **0.80** | 0.829 | 3 min | 11 min |
| qwen3-embedding:0.6b | 0.853 | 0.73 | 0.755 | ~11 min | 21 min |
| nomic-embed-text | 0.798 | 0.67 | 0.786 | 6 min | 5 min |
| BM25 only (no model) | 0.634 | 0.50 | — | — | — |

¹ The M1 Pro run shared Ollama with another indexing job and was short of memory
for the first three models, and Ollama's runner stalled twice (see [Limits](#limits)),
so its times are upper bounds, not a hardware comparison. ² Too slow on the GTX 1650
(4 GB) to index the whole library — about 6 hours for 15,503 chunks — so it is only a
quality ceiling.

### Phase 2 — all docs sets (Gitea 28, Milvus 3.0, Next.js 16.4.5: 15,503 chunks, 60 questions) ³

| Model | Hybrid MRR | Hybrid MRR, scoped ⁴ | Dense MRR | BM25 MRR | Index time, GTX 1650 | Index time, M1 Pro |
|---|---|---|---|---|---|---|
| embeddinggemma | 0.733 | **0.759** | **0.801** | 0.526 | **18 min** | **33 min** |
| embeddinggemma-2 | 0.721 | 0.748 | 0.725 | 0.526 | 40 min | 39 min |
| qwen3-embedding:0.6b | 0.711 | 0.715 | 0.672 | 0.526 | 61 min | 82 min (one stall) |
| nomic-embed-text | 0.649 | 0.652 | 0.687 | 0.526 | interrupted | 41 min |

³ The question set covers Gitea and Milvus only; Next.js is in the index as
distractor text. ⁴ Scoped: each question limited to its library. M1 Pro phase-2
times are for the 13,670 chunks not already indexed in phase 1.

### What it shows

- Hybrid beats BM25 alone by a wide margin with every model.
- **embeddinggemma is the best small model**: top or joint-top on every phase-2
  score and the fastest to index on both machines, so it is now the default.
  qwen3-embedding:0.6b, the previous default, is third on quality and the slowest
  to index — which matters every time a docs set is ingested. On a machine that
  has not run the bake-off, run `ollama pull embeddinggemma` and
  `python -m search index` once.
- On the full corpus, **meaning-only search beats hybrid search** for embeddinggemma
  (0.801 vs 0.733) and for nomic-embed-text (0.687 vs 0.649): BM25 adds noise there.
  Worth testing a weighted ranker (Milvus's `WeightedRanker`) or a different `rrf_k`
  instead of plain RRF before settling the search mode.
- The 4B model is only slightly better than embeddinggemma on Gitea (0.894 vs 0.883
  hybrid) and far slower, so it is not worth the cost on either machine.
- Next.js has no test questions yet; questions for it would make the corpus-wide
  numbers more representative.

## Limits

- Milvus Lite has only the `standard` analyzer — no stemming ("registering" won't
  keyword-match "registration"); meaning search covers that.
- BM25 word statistics are per storage segment, not global, in Milvus Lite.
- Ollama's model runner occasionally stalls mid-request (seen twice on an M1 Pro
  during the bake-off, with two indexing jobs sharing Ollama). The indexer then waits
  up to 10 minutes before retrying. `ollama stop <model>` clears it at once; the
  indexer's retry loads a fresh runner.
- Indexing speed is bound by the GPU (GTX 1650, 4 GB). See the throughput table.
- Moving to Milvus Standalone 3.0 later (for the text highlighter, global BM25
  statistics, more analyzers) needs only a different URI in `config.py`; the
  schema and code are the same.
