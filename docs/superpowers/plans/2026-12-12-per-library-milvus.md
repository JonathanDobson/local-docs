# Per-library Milvus Lite servers — Phase 1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Search runs on one Milvus Lite server per library, started on demand and stopped when idle, selectable by a `layout` setting, with a loading indicator in the web GUI, so search memory scales with the libraries in use.

**Architecture:** A new `search/libserver.py` owns per-library data dirs, a small supervisor process per library (start, load, idle shutdown), cross-process start locking and LRU eviction. `store.client_for(s, library)` hands every caller (web, MCP, CLI, indexer, eval) the right client for the active layout; the search/ranking code is unchanged. `search split` copies rows from the shared collection into each library's own collection without re-embedding.

**Tech Stack:** Python 3.14, pymilvus 3.0.2, milvus-lite 3.2.2, stdlib `http.server`, vanilla JS in `search/web.html`, pytest (new, dev only).

**Spec:** `docs/superpowers/specs/2026-12-12-per-library-milvus-design.md`

## Global Constraints

- Work only in the worktree `~/local-docs-per-library` (branch `per-library-milvus`). Never edit, checkout or reset `~/local-docs`; it is the live install.
- Integration steps read real data via `LOCALDOCS_ROOT=$HOME/local-docs` (Task 1). Never write to `$HOME/local-docs/.search/milvus` or `.search/state/`; new data goes only under `.search/libs/`.
- Every Milvus server binds to `127.0.0.1` only (rule 8). Library server ports: 19600–19699.
- `layout` default stays `"shared"` on this branch; `shared` must behave exactly as today.
- Settings: `"layout": "shared"`, `"idle_minutes": 15`, `"max_servers": 3`, `"index_overrides": {}`.
- No changes to chunking, embeddings, models, ranking or anything under `libraries/`.
- Pass mark (spec): over all 60 eval questions in Hybrid mode, per-library within one question of shared at each of r@1, r@5, r@10, and MRR within 0.01. On a fail: stop and report; no ranking changes.
- Web page copy while loading: `Loading <name> docs… about <N> s`; search button `Waiting for docs`; failure shows the error and `Try again`.
- MCP message with no library in per-library layout, verbatim: `Name a library: call docs_list and pass its slug as \`library\`.`
- New terms go into `GLOSSARY.md` in the same change (rule 9).
- Run Python as `.venv/bin/python` from the worktree root (`.venv` is a symlink to the live venv, Task 1).

## Review Focus

1. Two clients (web page + an MCP session) ask for the same stopped library at the same moment → exactly one server starts; both searches succeed. (Task 3 test `test_concurrent_start_single_server`.)
2. A library's server is evicted or idles out between a client's searches → the next search restarts it transparently instead of failing with a connection error. (Task 4 test `test_with_library_retries_after_server_gone`.)
3. A library with no per-library data yet (never split/indexed) is chosen in per-library layout → clear error naming `search split <slug>`, not a hang until timeout. (Task 3 test `test_missing_library_data_errors_fast`.)
4. Supervisor's child `milvus-lite` crashes → `server.json` is removed and status reads `stopped`, not `ready` forever. (Task 2 test `test_supervisor_cleans_up_when_child_dies`.)
5. Web page: user switches library while the previous one is still loading → the bar shows the newest choice and a stale "ready" does not run a search on the wrong library. (Task 7 manual check step.)

---

## File structure

| File | Responsibility |
|---|---|
| `search/config.py` (modify) | `LOCALDOCS_ROOT` override; new settings fields |
| `search/libserver.py` (create) | per-library paths, registry files, supervisor, start/lock/evict/stop, status |
| `search/store.py` (modify) | `create_collection` options; `client_for`; `with_library`; `LibraryRequired` |
| `search/split.py` (create) | copy shared rows into per-library collections |
| `search/indexer.py` (modify) | write to the library's server and its `state.json` in per-library layout |
| `search/evalcompare.py` (create) | compare two eval JSON files against the pass mark |
| `search/cli.py` (modify) | `lib-server`, `split`, `eval-compare`; `down`/`stats`/`eval`/`search` layout-aware |
| `search/web.py`, `search/web.html` (modify) | library status/start endpoints, loading bar, no "All libraries" in per-library layout |
| `search/mcp_server.py` (modify) | require `library`; report load time |
| `search/settings.json`, `search/README.md`, `GLOSSARY.md`, `CLAUDE.md`, `skills/docs-library/SKILL.md` (modify) | settings and docs |
| `tests/` (create), `tools/requirements-dev.txt` (create) | pytest suite |

---

### Task 1: Worktree setup, test harness, settings

**Files:**
- Create: `tools/requirements-dev.txt` (`pytest>=8`), `tests/conftest.py`, `tests/test_config.py`
- Modify: `search/config.py`, `search/settings.json`

**Interfaces:**
- Produces: `config.ROOT/LIBS/DATA` honour env `LOCALDOCS_ROOT`; `Settings.layout: str`, `Settings.idle_minutes: int`, `Settings.max_servers: int`, `Settings.index_overrides: dict[str, str]`; `config.LIB_PORTS = range(19600, 19700)`.
- Produces (tests): fixture `milvus_server(tmp_path) -> (port: int, client: MilvusClient)` starting a real `milvus-lite server` on a free port in a temp dir, torn down after; marker `milvus` for tests that need it.

- [ ] **Step 1: Link the venv and install pytest**
  Run: `ln -s ~/local-docs/.venv ~/local-docs-per-library/.venv && .venv/bin/pip install -r tools/requirements-dev.txt`
  Expected: `Successfully installed pytest-…`
- [ ] **Step 2: Write failing tests** in `tests/test_config.py`:
  `test_root_override` (with `LOCALDOCS_ROOT=/x` re-imported config → `ROOT == Path("/x")`, `LIBS == Path("/x/libraries")`, `DATA == Path("/x/.search")`); `test_layout_defaults` (settings JSON without the new keys → `layout == "shared"`, `idle_minutes == 15`, `max_servers == 3`, `index_overrides == {}`); `test_layout_env_override` (`LOCALDOCS_LAYOUT=per-library` → `layout == "per-library"`); `test_bad_layout_rejected` (`"layout": "both"` → `SystemExit`).
- [ ] **Step 3: Run** `.venv/bin/python -m pytest tests/test_config.py -v` → FAIL.
- [ ] **Step 4: Implement** in `search/config.py`; `load()` reads settings from a path argument defaulting to `SETTINGS` so tests can pass a temp file. Add the four keys to `search/settings.json` with the Global Constraints values. Write `tests/conftest.py` with the `milvus_server` fixture and register the `milvus` marker.
- [ ] **Step 5: Run** `.venv/bin/python -m pytest -v` → PASS. Also `LOCALDOCS_ROOT=$HOME/local-docs .venv/bin/python -m search stats` lists `docs_embeddinggemma` → shared layout unchanged.
- [ ] **Step 6: Commit** `git commit -m "search: LOCALDOCS_ROOT override, layout settings, pytest harness"`

### Task 2: Per-library paths and the supervisor

**Files:**
- Create: `search/libserver.py`, `tests/test_libserver_supervisor.py`
- Modify: `search/store.py` (`create_collection`)

**Interfaces:**
- Produces:
  - `lib_dir(slug: str) -> Path` = `DATA/"libs"/slug`; files `milvus/`, `server.json`, `last_used`, `state.json`, `start.lock`, `meta.json`.
  - `read_server(slug) -> dict | None` (`{"pid", "port", "ready": bool, "started"}`; None if missing or pid dead — and removes a stale file).
  - `read_meta(slug) -> dict` (`{"chunks": int, "last_start_s": float}`; `{}` if missing); `write_meta(slug, **fields)` merges.
  - `touch(slug) -> None`; `last_used(slug) -> float` (mtime, 0 if missing).
  - `pick_port(is_free: Callable[[int], bool], ports=config.LIB_PORTS) -> int` (first free; `SystemExit` if none).
  - `should_stop(last_used: float, now: float, idle_minutes: int) -> bool` (`now - last_used >= idle_minutes*60`).
  - `serve(s: Settings, slug: str) -> int` — the supervisor main loop (exit code).
  - `store.create_collection(c, name, dim, *, partition_key: bool = True, dense_index: str = "HNSW")` — `partition_key=False` omits it on `library`; `dense_index="HNSW_SQ"` uses that index type (params `{"M": 16, "efConstruction": 200}` for both, plus whatever quantization parameter `milvus_lite/index/faiss_hnsw_sq.py` reads, set to 8-bit). The indexer and `split` both pass `dense_index=s.index_overrides.get(slug, "HNSW")`.

- [ ] **Step 1: Write failing tests:** `test_should_stop` (idle 15: 899 s → False, 900 s → True); `test_pick_port_skips_busy` (is_free false for 19600 → 19601); `test_pick_port_none_free` → `SystemExit`; `test_read_server_removes_stale` (server.json with a dead pid → None and file gone); `test_meta_merge`; `@milvus test_create_collection_without_partition_key` (schema has no partition key; insert + `count(*)` works); `@milvus test_supervisor_lifecycle` (seed a tiny collection for slug `t` under `tmp/.search/libs/t/milvus`, run `serve` in a subprocess with `LOCALDOCS_ROOT=tmp`, `idle_minutes` patched to 0.02 via `LOCALDOCS_IDLE_MINUTES`: server.json appears with `ready: true` and a port that answers a search; after idle it disappears and the process exits 0; `meta.json` has `last_start_s`); `@milvus test_supervisor_cleans_up_when_child_dies` (kill the child milvus-lite pid → server.json removed, supervisor exits non-zero within 35 s).
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement.** `serve`: refuse if `lib_dir/milvus` has no collection (`SystemExit("no per-library data for <slug>; run: python -m search split <slug>")`); pick port; `Popen` `milvus-lite server --data-dir … --host 127.0.0.1 --port …` (log to `lib_dir/milvus-lite.log`, `start_new_session=True`); write server.json `ready: false`; wait for port; `MilvusClient.load_collection(s.collection)`; write `ready: true`, `write_meta(last_start_s=…)`, `touch`; loop every 30 s (`LOCALDOCS_CHECK_SECONDS` overrides for tests): exit cleanly on `should_stop`, exit 1 if the child died; SIGTERM/SIGINT handler terminates the child; always remove server.json on exit. Add `LOCALDOCS_IDLE_MINUTES` env override to config (float).
- [ ] **Step 4: Run** `.venv/bin/python -m pytest tests/test_libserver_supervisor.py -v` → PASS.
- [ ] **Step 5: Commit** `git commit -m "search: per-library supervisor with idle shutdown"`

### Task 3: Starting, locking, evicting and stopping library servers

**Files:**
- Modify: `search/libserver.py`; Create: `tests/test_libserver_manager.py`

**Interfaces:**
- Consumes: Task 2 functions.
- Produces:
  - `ensure_running(s, slug, timeout: float = 120) -> int` (port) — flock `start.lock`; if `read_server` is ready and port answers, return; else evict if needed, launch `python -m search lib-server <slug>` detached (env carries `LOCALDOCS_ROOT`), wait for `ready`; raises `SystemExit` with the supervisor log tail on failure/timeout; fails within 2 s if the library has no data dir.
  - `choose_evict(running: list[tuple[str, float]], max_servers: int) -> list[str]` — slugs (oldest `last_used` first) to stop so one more fits.
  - `running_servers() -> list[tuple[str, float]]` (slug, last_used) for libraries with a live server.json.
  - `stop(slug) -> bool` (SIGTERM supervisor, wait ≤10 s, True if it was running); `stop_all() -> list[str]`.
  - `status(slug) -> dict` = `{"state": "stopped"|"starting"|"ready", "chunks": int|None, "expected_seconds": float}`; `starting` when `start.lock` is held or server.json has `ready: false`. `expected_seconds` = `meta.last_start_s` if present, else `0.5 + 6.0 * chunks / 58147`.
  - `start_async(s, slug) -> None` — runs `ensure_running` on a daemon thread; errors are kept and reported by `status` as `{"state": "error", "error": str}` until the next start.

- [ ] **Step 1: Write failing tests:** `test_choose_evict` (3 running, max 3 → the oldest one; 2 running → `[]`; max 1 with 2 running → both oldest); `test_status_stopped_and_expected` (no files, meta chunks 58147 → `stopped`, `expected_seconds == 6.5`); `test_missing_library_data_errors_fast` (`ensure_running` on an empty slug raises in < 2 s with text containing `search split`); `@milvus test_ensure_running_then_stop`; `@milvus test_concurrent_start_single_server` (two threads + one subprocess call `ensure_running` for the same slug → same port, exactly one supervisor pid); `@milvus test_eviction_respects_max_servers` (`max_servers=1`, start `a` then `b` → `a` stopped); `test_start_async_error_reported` (missing data → status `error` with message).
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement** with `fcntl.flock`; no new dependencies.
- [ ] **Step 4: Run** → PASS.
- [ ] **Step 5: Commit** `git commit -m "search: start, lock, evict and stop library servers"`

### Task 4: Layout-aware clients in the store

**Files:**
- Modify: `search/store.py`; Create: `tests/test_store_layout.py`

**Interfaces:**
- Consumes: `libserver.ensure_running`, `libserver.touch`.
- Produces:
  - `class LibraryRequired(Exception)`; message is the MCP sentence from Global Constraints.
  - `client_for(s, library: str | None) -> MilvusClient` — shared layout: today's `client(s)` (cached); per-library: requires `library` (else `LibraryRequired`), `ensure_running`, cached client per (slug, port), `touch`.
  - `with_library(s, library, fn: Callable[[MilvusClient], T]) -> tuple[T, float | None]` — returns `fn`'s result and the seconds spent starting a server (None if it was already ready); on a connection/`MilvusException` it drops the cached client and retries once.
  - `search()` signature unchanged.

- [ ] **Step 1: Write failing tests:** `test_shared_layout_ignores_library` (monkeypatched `client` → same object for `None` and `"gitea"`); `test_per_library_requires_library` (`LibraryRequired`, message exact); `@milvus test_with_library_reports_start_time` (stopped → float; second call → None); `@milvus test_with_library_retries_after_server_gone` (call, `libserver.stop(slug)`, call again → result, no exception).
- [ ] **Step 2: Run** → FAIL. **Step 3: Implement.** **Step 4: Run** → PASS.
- [ ] **Step 5: Commit** `git commit -m "search: layout-aware client_for and with_library"`

### Task 5: `search split` — build per-library collections from the shared one

**Files:**
- Create: `search/split.py`, `tests/test_split.py`; Modify: `search/cli.py`

**Interfaces:**
- Consumes: `store.create_collection(..., partition_key=False, dense_index=s.index_overrides.get(slug, "HNSW"))`, `libserver.lib_dir`, `write_meta`.
- Produces: `split(s, slug: str | None = None, log=print) -> dict[str, dict]` → per slug `{"rows": int, "skipped": bool, "seconds": float}`; CLI `python -m search split [slug]`.

Behaviour: needs the shared server (`store.client(s)`); for each library from `indexer.docs_sets()` (one per slug): if the library's own count equals the shared count → `skipped`; else start a temporary milvus-lite on a free port against `lib_dir/milvus` (fresh dir if counts differ), create the collection, copy with `query_iterator` (`batch_size=2000`, fields = all stored fields except `sparse`), compare counts (`SystemExit` on mismatch), stop it; write `state.json` from `.search/state/<collection>.json` entries under `libraries/<slug>/`; `write_meta(chunks=…)`. One library at a time; refuses to run while that library's supervisor is running.

- [ ] **Step 1: Write failing tests:** `test_state_subset` (pure helper `state_for(shared_state, slug)` keeps only `libraries/<slug>/` keys); `@milvus test_split_copies_and_skips` (shared fixture collection with libraries `a` (3 rows) and `b` (2) → split → own counts 3/2, `state.json` subsets, meta chunks; second run → both `skipped`); `@milvus test_split_preserves_search` (same BM25 and dense top hit for a query in the shared vs per-library copy).
- [ ] **Step 2: Run** → FAIL. **Step 3: Implement.** **Step 4: Run** → PASS.
- [ ] **Step 5: Commit** `git commit -m "search: split shared index into per-library collections"`

### Task 6: Indexer, CLI and eval in per-library layout

**Files:**
- Modify: `search/indexer.py`, `search/cli.py`; Create: `search/evalcompare.py`, `tests/test_evalcompare.py`, `tests/test_indexer_layout.py`

**Interfaces:**
- Consumes: `store.client_for`, `libserver.*`, `split` (none).
- Produces: `indexer.index(...)` unchanged signature; in per-library layout it groups sets by slug, uses `client_for(s, slug)` and `lib_dir(slug)/"state.json"`, creates a missing per-library collection with `partition_key=False`, updates `meta.chunks`, and stops the library's server afterwards unless it was already running. `evalcompare.compare(shared: dict, perlib: dict) -> tuple[bool, str]` applying the pass mark to `summary.modes.hybrid` (`n` × r@k gives question counts) and listing every moved question per mode from `detail`.
- CLI: `lib-server <slug>` → `libserver.serve`; `down` → shared stop + `stop_all()`; `stats` in per-library layout prints each library: chunks (meta), `running`/`stopped`, port; `search` uses `client_for`; `eval` in per-library layout requires `--scoped` (else `SystemExit("per-library layout: use --scoped")`) and adds `_perlib` to the output filename; `eval-compare <shared.json> <perlib.json>` prints the report, exit 0 on pass, 1 on fail. `LOCALDOCS_MODEL` set in per-library layout → `SystemExit("model comparison runs in shared layout")`.

- [ ] **Step 1: Write failing tests:** `test_compare_pass` (one question moved 1→2, MRR −0.007 → pass, report lists it); `test_compare_fail_r5` (two questions leave the top 5 → fail, names them); `test_compare_fail_mrr` (MRR −0.011 → fail); `test_compare_improvement_passes` (+3 at r@5 → pass); `@milvus test_index_per_library_writes_own_state` (tmp `LOCALDOCS_ROOT` with a 2-file library, stub `Embedder.documents` returning fixed 8-dim vectors and `dim` 8 → `state.json` under `libs/<slug>/`, shared `.search/state/` untouched, server stopped afterwards).
- [ ] **Step 2: Run** → FAIL. **Step 3: Implement.** **Step 4: Run** → PASS.
- [ ] **Step 5: Commit** `git commit -m "search: per-library indexer, CLI commands and eval-compare"`

### Task 7: Web GUI — library status, loading bar

**Files:**
- Modify: `search/web.py`, `search/web.html`; Create: `tests/test_web.py`

**Interfaces:**
- Consumes: `libserver.status`, `libserver.start_async`, `store.with_library`, `LibraryRequired`.
- Produces:
  - `GET /api/config` → `{"layout": "shared"|"per-library"}`.
  - `GET /api/library?slug=x` → `libserver.status(x)` plus `"name"` from the manifest; 404 for an unknown slug.
  - `POST /api/library/start?slug=x` → 202 `{"state": "starting"}` (same Host check as GET; 404 unknown slug).
  - `/api/search` in per-library layout: missing library → 400 `{"error": <LibraryRequired message>}`; response adds `"loaded_seconds"` when a server was started.

- [ ] **Step 1: Write failing tests** (start `ThreadingHTTPServer` on port 0 with `libserver` monkeypatched): `test_config_endpoint`; `test_library_status_unknown_404`; `test_start_returns_202_and_calls_start_async`; `test_post_rejects_foreign_host` (Host `evil.com` → 403); `test_search_requires_library_per_library` (400, exact message); `test_shared_layout_search_unchanged` (no `/api/library` calls needed; `library` optional).
- [ ] **Step 2: Run** → FAIL. **Step 3: Implement `web.py`.** **Step 4: Run** → PASS.
- [ ] **Step 5: Implement `web.html`** (no test harness for JS; verified in Step 6):
  - On load, fetch `/api/config`. Per-library: no "All libraries" option; first option `Choose a library…` (value `""`, disabled search button); initial value from URL `scope`, else `localStorage["ld.scope"]`.
  - On library change (and on load with a library chosen): `POST /api/library/start`, then poll `GET /api/library` every 500 ms. While `starting`/`stopped`: a bar under the search box with spinner and a progress bar filling over `expected_seconds`, text `Loading <name> docs… about <N> s`; search button text `Waiting for docs`, disabled; a submitted query waits and runs on `ready`. On `error`: bar shows the error and a `Try again` button (re-POSTs). Each poll loop carries a generation counter; a reply for an older choice is ignored (Review Focus 5).
  - Shared layout: page unchanged.
- [ ] **Step 6: Manual check** in the built-in browser against a worktree web server (`LOCALDOCS_ROOT=$HOME/local-docs LOCALDOCS_LAYOUT=per-library .venv/bin/python -m search web --port 7711`, after Task 9's split of at least gitea and entra): choose entra → bar shows `Loading Entra … about 7 s`, then results for a typed query; switch to gitea mid-load → bar shows gitea, no entra results appear; stop entra's server by hand → next search reloads it. Screenshot each state. Check `--port 7710` default page in shared layout is unchanged.
- [ ] **Step 7: Commit** `git commit -m "web: per-library loading bar and library status endpoints"`

### Task 8: MCP server, skill and docs

**Files:**
- Modify: `search/mcp_server.py`, `skills/docs-library/SKILL.md`, `search/README.md`, `GLOSSARY.md`, `CLAUDE.md`; Create: `tests/test_mcp.py`

**Interfaces:**
- Consumes: `store.with_library`, `LibraryRequired`.
- Produces: `docs_search` in per-library layout returns the `LibraryRequired` message (no server started) when `library` is empty; otherwise appends `(loaded <slug> in <N> s)` to the reply when a server was started. Shared layout unchanged. `INSTRUCTIONS` adds: always pass `library`; the first search in a library can take a few seconds (entra about 7 s).

- [ ] **Step 1: Write failing tests:** `test_docs_search_requires_library_per_library` (exact message; `ensure_running` not called); `test_docs_search_reports_load_time` (`with_library` stubbed → `(hits, 6.8)` → reply ends with `(loaded entra in 6.8 s)`); `test_shared_layout_no_library_ok`.
- [ ] **Step 2: Run** → FAIL. **Step 3: Implement.** **Step 4: Run** → PASS.
- [ ] **Step 5: Docs.** `SKILL.md` step 3: always pass `library`, first search may take seconds. `README.md`: a "Layouts" section (settings, data layout, supervisor, `split`, `eval-compare`, memory table from the spec). `GLOSSARY.md`: *layout*, *library server*, *supervisor*, *split*, *idle shutdown*, *eviction*. `CLAUDE.md` layout block: `.search/libs/`. 
- [ ] **Step 6: Commit** `git commit -m "mcp: require library in per-library layout; docs and glossary"`

### Task 9: Split everything, measure, evaluate (no code)

Runs against the live data via `LOCALDOCS_ROOT=$HOME/local-docs`, in shared layout for the split. Writes only under `$HOME/local-docs/.search/libs/` and `.search/eval/`.

- [ ] **Step 1:** Delete the spike copies: `rm -rf ~/.cache/local-docs-spike`.
- [ ] **Step 2: Split** (shared server running; ~15 min; expect the shared server to swap): `LOCALDOCS_ROOT=$HOME/local-docs .venv/bin/python -m search split 2>&1 | tee /tmp/split.log`. Expected: every library's rows equal its shared count (347,107 total); twilio-node 0 rows is fine.
- [ ] **Step 3: Eval both layouts:** `… -m search eval --scoped` (shared) and `LOCALDOCS_LAYOUT=per-library … -m search eval --scoped`; then `… -m search eval-compare <shared.json> <perlib.json>`. Expected: `PASS`. On `FAIL`: stop and report the moved questions to the user.
- [ ] **Step 4: Measure** (per-library layout, from a stopped state): for gitea, milvus, entra — start time (`with_library` seconds), RAM after load and after 10 searches (`/proc/<milvus-lite pid>/status` VmRSS/VmHWM); shared server search time for the same 10 queries. Write the table into `search/README.md` "Layouts" and the spec's Spike results section ("Phase 1 measurements").
- [ ] **Step 5: Idle and cap check:** with `LOCALDOCS_IDLE_MINUTES=1`, search gitea, wait 2 min → `stats` shows it stopped. Search 4 libraries in turn → never more than 3 running.
- [ ] **Step 6: HNSW_SQ on entra (only if the user asks after seeing Step 4):** set `index_overrides: {"entra": "HNSW_SQ"}`, move `libs/entra` aside, `split entra`, measure, spot-check 10 entra queries against shared top-5; keep only if RAM drops and results hold.
- [ ] **Step 7: Commit** `git commit -m "docs: phase 1 measurements and eval results"` and push the branch: `git push -u origin per-library-milvus`.

### Task 10: Cut-over (only with the user's OK)

Not part of the branch's code. Present Task 9's results and ask before each step.

- [ ] Open a PR for `per-library-milvus` into `main`.
- [ ] After merge: in `~/local-docs`, the user (or Claude with their OK) checks out `main`, pulls, sets `"layout": "per-library"` in `search/settings.json`, runs `search down` (stops the shared server), `tools/web.sh restart`, and restarts Claude sessions.
- [ ] With OK: update `~/.local/bin/codesearch-boot` to drop `search up` and the test search (keep `tools/web.sh start`); tell the user the env dashboard will show :19541 as down.
