# SQLite 3.53.1 — overview

The official SQLite documentation for release **3.53.1** (2026-05-05), from the documentation archive of that release. It covers
SQL and how a database behaves. The C interface is left out.

## Layout

- `content/sql/` — one page per statement (`lang_select.md`, `lang_insert.md`, `lang_upsert.md`, …), functions, JSON, FTS5.
- `content/tables-and-types/` — types, STRICT tables, foreign keys, AUTOINCREMENT, partial and expression indexes.
- `content/transactions-and-files/` — WAL, locking, isolation, atomic commit, backup, corruption, in-memory databases.
- `content/settings-and-errors/` — every PRAGMA, limits, all result codes.
- `content/performance/` — query planner and `EXPLAIN QUERY PLAN`.
- `content/about/` — when to use SQLite, FAQ, command-line shell. `content/release-notes/` — 3.53.0 and 3.53.1.

## Where to look for…

| Task | File (in `content/`) |
|---|---|
| "database is locked" (this is `SQLITE_BUSY`) | `settings-and-errors/rescode.md`, `sql/lang_transaction.md`, `transactions-and-files/wal.md` section 9 |
| Wait for a lock instead of failing | `settings-and-errors/pragma.md` (`busy_timeout`) |
| Several readers and one writer | `transactions-and-files/wal.md`, `transactions-and-files/isolation.md` |
| Insert or update (`ON CONFLICT … DO UPDATE`) | `sql/lang_upsert.md` |
| `INSERT OR IGNORE`, `OR REPLACE` | `sql/lang_conflict.md` |
| Get the new row back | `sql/lang_returning.md` |
| `BEGIN IMMEDIATE` or `BEGIN` | `sql/lang_transaction.md` |
| Types, booleans, dates | `tables-and-types/datatype3.md`, `sql/lang_datefunc.md` |
| Reject wrong types | `tables-and-types/stricttables.md` |
| Foreign keys are not checked | `tables-and-types/foreignkeys.md` |
| Indexes, and is my index used? | `sql/lang_createindex.md`, `performance/eqp.md` |
| Copy a live database | `sql/lang_vacuum.md` (`VACUUM INTO`), `transactions-and-files/backup.md` |
| Largest sizes | `settings-and-errors/limits.md` |

## Version notes

- 3.53.0 lets `ALTER TABLE` add and remove NOT NULL and CHECK constraints, and adds `json_array_insert()`.
- 3.51.3 and later contain the fix for the rare WAL-reset corruption bug (`transactions-and-files/wal.md`, section 11).

## Search tips

- The docs say "UPSERT" for insert-or-update, "rowid" for the internal key and "affinity" for a column's preferred type.
- `ON CONFLICT` has two meanings: a constraint setting (`lang_conflict.md`) and the UPSERT clause (`lang_upsert.md`).
