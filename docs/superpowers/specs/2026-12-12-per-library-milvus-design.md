# Per-library Milvus Lite servers — design

Status: approach and pass mark approved; spike measured · 2026-12-12 · branch `per-library-milvus`

## Why

The single Milvus Lite server (`milvus-lite server`, port 19541) holds the whole
index in memory: 347,107 chunks from 39 libraries. Measured on 2026-12-12:

| State | RAM | Swap |
|---|---|---|
| Normal use | 4.3–7.3 GB | up to 2.8 GB |
| Collection released | 4.4 GB | — |
| Reloaded (2.6 s) | 4.8 GB | — |

WSL has 16 GB, so this one process pushes everything else into swap. Most searches,
by people in the web GUI and by agents, need only one or two libraries.

We keep Milvus, because changing the store risks result quality and we can't yet
measure that risk well. A different store can be explored in a later phase.

## What we learned (constraints)

- **Milvus Lite 3.2.2 can't load or release single partitions.** `LoadPartitions` and
  `ReleasePartitions` return UNIMPLEMENTED (`milvus_lite/adapter/grpc/servicer.py`;
  `libraries/milvus/3.0/content/docs/getstarted/milvus_lite.md`, "Supported features and limits").
- **Releasing a collection frees only its search indexes (~2.9 GB).** The rows (text,
  keyword field, vectors) stay in the server's memory (`engine/collection.py` `release()`).
  The only way to free them is to stop the process.
- **One process per data directory** (a file lock), writes to a collection must be
  serialized, and there is no authentication, so servers bind to 127.0.0.1 only (rule 8).
- `mmap`, float16 vectors and PQ indexes aren't supported; `HNSW_SQ` and `IVF_SQ8` are.
- Search indexes are saved to disk, so a collection that has been loaded once loads
  again in seconds.

## Goals

1. Memory scales with the libraries in use: a small library costs a few hundred MB,
   entra (the largest, 58k chunks) about 1.7 GB, and nothing when idle (measured; see
   Spike results).
2. Results at least as good as today's for a search scoped to a library (checked with
   `search eval --scoped`).
3. The web GUI makes it obvious when a library is loading, and how long it should take.
4. Agents (the `docs-library` MCP server) keep working, with a clear message when they
   must name a library.
5. During the trial, a setting switches back to today's single shared server.

## Non-goals

- A new store (SQLite or anything else): a later phase.
- Changing chunking, embeddings, models or ranking. No re-embedding.
- Changing anything under `libraries/`.

## Anti-goals (failure even if it works)

- Worse results than today for scoped searches.
- An agent or the page waiting with no explanation.
- A Milvus server listening on anything but 127.0.0.1.
- Losing or overwriting the existing shared index before the new layout has proved itself.

## Approaches considered

| | Approach | Trade-off | Decision |
|---|---|---|---|
| A | Replace Milvus with SQLite (FTS5 + memory-mapped vectors) | Lowest memory (tens of MB), but a different keyword scorer and vector search, so result quality must be re-proven | Later phase |
| B | Shrink the one server (`HNSW_SQ`, store text once, nightly restart) | Little code, but still ~3 GB with every library always in memory | Not chosen; `HNSW_SQ` may come back in phase 3 |
| C1 | Load and release partitions per library in the one server | Not possible in Milvus Lite 3.2.2 (see constraints) | Ruled out |
| **C2** | **One Milvus Lite server per library, started on demand, stopped when idle** | Same data, indexes and ranking as today; memory freed when a process exits; a few seconds' wait on first use; more processes to manage | **Chosen** |

## Design

### Setting

`search/settings.json` gains `"layout": "shared" | "per-library"` (default `"shared"`
until the eval passes; then flip it). Plus `"idle_minutes": 15` and `"max_servers": 3`
(3, not 4, because entra alone peaks at 2.25 GB). Optional per-library index override,
`"index_overrides": {"entra": "HNSW_SQ"}`, tried in phase 1 on entra only if its 1.7 GB is too
much; it counts only if entra-scoped results stay as good (spot-checked, as entra has no eval
questions).
Everything below applies only in `per-library` layout; `shared` behaves exactly as today.

### Data layout

```
.search/libs/<slug>/
  milvus/          Milvus Lite data dir for this library (all its versions)
  server.json      {"pid": ..., "port": ..., "started": ...}  while running
  last_used        touched on every search; its mtime drives idle shutdown
  state.json       the indexer's file → hash state for this library
  start.lock       held while a server is being started
```

Each library's collection has the same name and schema as today's (`docs_<model>`,
same fields, HNSW + BM25 + inverted indexes), except `library` is no longer a partition
key (one library per collection, so it isn't needed). `.search/milvus/` (the shared index)
is left untouched.

### Library servers

- `python -m search lib-server <slug>` is a small supervisor. It picks a free port in
  19600–19699, starts `milvus-lite server --data-dir .search/libs/<slug>/milvus --host
  127.0.0.1 --port <port>` as its child, loads the collection, then writes `server.json`.
  Every 30 s it checks `last_used`; after `idle_minutes` without use it stops the child,
  removes `server.json` and exits.
- **Starting** (in `store.py`): a client that needs a library takes `start.lock` (flock),
  checks `server.json` and that the port answers, and otherwise launches the supervisor
  detached and waits for `server.json` (timeout 120 s). Two clients asking at once start
  only one server.
- **Cap:** before starting a new server, if `max_servers` are running, the least recently
  used one is stopped. A client whose server disappears mid-search retries once (which
  starts it again).
- `search down` stops every library server (and the shared one); `search stats` lists each
  library with chunk count and running / stopped.

### Search

`store.search()` takes a library (MVP: exactly one). In per-library layout it gets that
library's client (starting the server if needed), touches `last_used`, and runs today's
search code unchanged: the same two searches, fusion, weights, duplicate collapsing and
labels. The `library ==` filter is kept, although the collection holds only that library:
it costs little and guards against a copy that ever held other rows. The version and
doc-type filters stay too.

### Web GUI

- The library dropdown loses "All libraries" in per-library layout. It starts on the last
  library used (kept in the URL as today, and in localStorage), or on "Choose a library…"
  with search disabled.
- New `GET /api/library?slug=x` returns `{state: "stopped" | "starting" | "ready", chunks,
  expected_seconds}`. New `POST /api/library/start?slug=x` starts the server in the
  background and returns at once.
- On choosing a library, the page calls start, then polls every 500 ms. While starting, a
  bar under the search box reads **"Loading Entra ID docs… about 8 s"** with a spinner and a
  progress bar. The search button shows "Waiting for docs"; a search typed meanwhile runs as
  soon as the library is ready.
- `expected_seconds` comes from the library's chunk count and the last measured start time
  (stored in `server.json` history). If a start fails, the bar shows the error and a
  "Try again" button.

### Agents (MCP)

- `docs_search` requires `library` in per-library layout. Without it, it returns: "Name a
  library: call docs_list and pass its slug as `library`." (no search, no server started).
- The tool waits for a starting server and says so in its reply: "(loaded entra in 9 s)".
- The INSTRUCTIONS text and `skills/docs-library/SKILL.md` say to always pass `library`,
  and that the first search in a library can take a few seconds.

### Building the per-library indexes (migration)

`python -m search split [slug]` copies rows from the shared collection into each library's
own collection: the shared server must be running; one library at a time, read with
`query_iterator` (all stored fields including `dense`; `sparse` is regenerated by the BM25
function on insert), batch insert, then the per-library state file is written from the
shared one, and row counts are compared. It is idempotent (a library whose count already
matches is skipped). No re-embedding. Peak memory is the shared server plus one library
server.

### Indexer

In per-library layout, `search index <slug>[/version]` writes to that library's server
(started on demand) and its `state.json`. `search index` with no selector goes through the
libraries one by one, stopping each server when done unless it was already running.

### Quality check

`python -m search eval --scoped` in each layout (60 questions: 30 milvus, 30 gitea). The one
expected source of difference is BM25's word statistics, which become per-library instead of
collection-wide. Results go in `.search/eval/` as today, plus a short note in `search/README.md`.
The report lists, per mode and per library, r@1/r@5/r@10/MRR for both layouts and every
question whose rank changed.

**Pass mark (decided 2026-12-12):** over all 60 questions in Hybrid mode, per-library is within
one question of shared at each of r@1, r@5 and r@10, and MRR is within 0.01. Dense and BM25
are reported but don't block. On a fail: stop and report the moved questions; no ranking
changes (non-goal).

Before the flip, also re-measure RAM and start time for gitea, milvus and entra, and add the
shared server's search time for comparison (not measured in the spike).

### Spike results (2026-12-12, throwaway copies, same rows and indexes)

Quality, 60 questions scoped to their library:

| Hybrid | Shared | Per-library |
|---|---|---|
| r@1 | 41/60 | 40/60 |
| r@5 | 54/60 | 55/60 |
| r@10 | 56/60 | 57/60 |
| MRR | 0.790 | 0.783 |

Moved in Hybrid: milvus-23 1→2, gitea-06 2→3, milvus-10 2→4, milvus-13 4→2, milvus-27 6→4,
milvus-25 miss→10. Dense essentially unchanged; BM25 moves both ways (per-library word
statistics). Meets the pass mark.

Per library server:

| Library | Chunks | Start + load | RAM loaded | RAM after searches | Peak | Disk |
|---|---|---|---|---|---|---|
| gitea | 1.8k | 0.6 s | 178 MB | 258 MB | 282 MB | 10 MB |
| nextjs | 4.8k | 0.5 s | 199 MB | 389 MB | 503 MB | 29 MB |
| milvus | 8.8k | 0.5 s | 225 MB | 510 MB | 789 MB | 52 MB |
| entra | 58k | 6.5 s | 1.4 GB | 1.7 GB | 2.25 GB | 411 MB |

Each server costs ~160 MB before data. Average search time 0.2–1.5 s including the first
searches after a start (some search data is built on first use). Copying entra's 58k rows
took 2 minutes and pushed the shared server into swap while it ran.

### Phase 1 measurements (2026-12-12, real split of the live index)

`split` copied 36 libraries, 347,107 rows, each matching its shared count, in about 14
minutes (entra 82 s, twilio-guides 66 s). WSL had 18 GB RAM and 16 GB swap; the shared
server peaked at 9.6 GB while being read, available RAM never fell below 6.3 GB, and no swap
was used.

Quality (`eval --scoped` in both layouts, then `eval-compare`): **PASS**. Hybrid r@1 41 → 40,
r@5 54 → 55, r@10 56 → 57, MRR 0.790 → 0.782. Moved in Hybrid: gitea-06 2→3, milvus-10 2→4,
milvus-13 4→2, milvus-20 7→6, milvus-23 1→2, milvus-25 miss→10, milvus-27 6→4. Dense r@10
58 → 59 (milvus-14 miss→9); BM25 moves both ways.

Per library server, started from stopped, then 10 searches (gitea and milvus: their first 10
eval questions; entra: 10 hand-written questions). Shared search time is the same 10 queries
against the shared server (7.2 GB, idle otherwise), same library filter:

| Library | Chunks | Start + load | RAM loaded | RAM after 10 searches | Peak | Search (per-library) | Search (shared) |
|---|---|---|---|---|---|---|---|
| gitea | 1.8k | 1.0 s | 297 MB | 321 MB | 321 MB | 49 ms | 973 ms |
| milvus | 8.8k | 1.0 s | 486 MB | 610 MB | 610 MB | 91 ms | 1,017 ms |
| entra | 58k | 1.9 s | 1.5 GB | 2.2 GB | 2.2 GB | 405 ms | 1,213 ms |

Entra starts faster than in the spike (1.9 s against 6.5 s) because the split writes its index
files to disk; the spike's copies built them on first load. Search time excludes the query
embedding.

Cap and idle (`LOCALDOCS_IDLE_MINUTES=1`): opening gitea, nextjs, milvus, then traefik left at
most 3 running (gitea, the least recently used, was stopped); every server stopped within 100 s
of its last search, and `stats` showed them stopped.

Web page (per-library layout, real data, built-in browser): choosing entra showed
`Loading Microsoft Entra … docs… about 1 s` with the bar and `Waiting for docs`, then
results; choosing stripe-guides and then gitea mid-load showed only gitea's bar, and the
waiting search ran once, on gitea.

## Phases

1. **MVP:** layout setting; `split`; library servers with idle shutdown and cap; one-library
   search in web GUI, MCP and CLI; loading indicator; per-library indexer; eval comparison.
   Then flip `layout` to `per-library` and stop the shared server.
2. **Several libraries at once:** multi-select (up to 3) in the web GUI and a list for MCP
   `library`; searches run on each library's server and are merged by fused score.
3. **Tidy up:** after a trial period, remove the shared layout and (with your OK) delete
   `.search/milvus` (2.5 GB); try `HNSW_SQ` per library; optional "All libraries" with a
   warning; update the boot script and env dashboard.
4. **Later:** explore a different store (approach A).

## Outside this repo (changed only with your OK)

- `~/.local/bin/codesearch-boot` runs `search up` and a test search at WSL boot. In
  per-library layout that would start the shared server again; it should start only the
  web page.
- The env dashboard (`~/ultravisit/tools/env-dashboard`) watches Milvus Lite on :19541 and
  will show it as down.
- The docs-library skill is symlinked from this repo, so its update ships with the branch.

## Memory expected

From the spike measurements:

| Libraries open | RAM (Milvus) |
|---|---|
| none (idle) | 0 |
| one small library (gitea, nextjs) | ~0.2–0.5 GB |
| one mid library (milvus, 8.8k chunks) | ~0.5–0.8 GB |
| entra (58k chunks) | ~1.4–1.7 GB, peak 2.25 GB |
| cap of 3, worst case (entra, twilio-guides, terraform-provider-aws) | ~4–5 GB |

Today: 4.7 GB steady, 8.7 GB peak.

Ollama's embedding model (~0.9 GB while loaded) is unchanged.

## Calls made in writing this up (correct any)

- **Switching back is an emergency fallback, not a live mirror.** In per-library layout the
  indexer writes only to library servers; the shared index falls behind. To switch back: set
  `layout` to `shared`, restart the web page (`tools/web.sh restart`) and Claude sessions
  (processes read settings once), then run `search index` in shared layout, which re-embeds
  only files changed since.
- **Comparing embedding models stays a shared-layout activity.** Per-library state files and
  data dirs hold only the model in `settings.json`; `LOCALDOCS_MODEL`, `bakeoff.sh` and
  unscoped `eval` keep working only in shared layout (they say so if run in per-library
  layout). Revisit when the shared layout is removed (phase 3).
- Library servers are started by the supervisor without importing more than it needs
  (no pymilvus in the supervisor beyond the one `load_collection` call), to keep each
  process's fixed cost low.

## Left to the builder

Port range and how a free port is picked, exact lock code, polling intervals, how
`expected_seconds` is estimated, the loading bar's look (matching `web.html`), and tests.
