# Query Language Understood by SQLite

## SQL As Understood By SQLite

SQLite understands most of the standard SQL
language. But it does [omit some features](https://sqlite.org/omitted.html)
while at the same time
adding a few features of its own. This document attempts to
describe precisely what parts of the SQL language SQLite does
and does not support. A list of [SQL keywords](lang_keywords.md) is
also provided. The SQL language syntax is described by
[syntax diagrams](https://sqlite.org/syntaxdiagrams.html).

The following syntax documentation topics are available:

- [aggregate functions](lang_aggfunc.md)
- [ALTER TABLE](lang_altertable.md)
- [ANALYZE](lang_analyze.md)
- [ATTACH DATABASE](lang_attach.md)
- [BEGIN TRANSACTION](lang_transaction.md)
- [comment](lang_comment.md)
- [COMMIT TRANSACTION](lang_transaction.md)
- [core functions](lang_corefunc.md)
- [CREATE INDEX](lang_createindex.md)
- [CREATE TABLE](lang_createtable.md)
- [CREATE TRIGGER](lang_createtrigger.md)
- [CREATE VIEW](lang_createview.md)
- [CREATE VIRTUAL TABLE](lang_createvtab.md)
- [date and time functions](lang_datefunc.md)
- [DELETE](lang_delete.md)
- [DETACH DATABASE](lang_detach.md)
- [DROP INDEX](lang_dropindex.md)
- [DROP TABLE](lang_droptable.md)
- [DROP TRIGGER](lang_droptrigger.md)
- [DROP VIEW](lang_dropview.md)
- [END TRANSACTION](lang_transaction.md)
- [EXPLAIN](lang_explain.md)
- [expression](lang_expr.md)
- [INDEXED BY](lang_indexedby.md)
- [INSERT](lang_insert.md)
- [JSON functions](json1.md)
- [keywords](lang_keywords.md)
- [math functions](lang_mathfunc.md)
- [ON CONFLICT clause](lang_conflict.md)
- [PRAGMA](../settings-and-errors/pragma.md)
- [REINDEX](lang_reindex.md)
- [RELEASE SAVEPOINT](lang_savepoint.md)
- [REPLACE](lang_replace.md)
- [RETURNING clause](lang_returning.md)
- [ROLLBACK TRANSACTION](lang_transaction.md)
- [SAVEPOINT](lang_savepoint.md)
- [SELECT](lang_select.md)
- [UPDATE](lang_update.md)
- [UPSERT](lang_upsert.md)
- [VACUUM](lang_vacuum.md)
- [window functions](windowfunctions.md)
- [WITH clause](lang_with.md)

The routines [sqlite3_prepare_v2()](https://sqlite.org/c3ref/prepare.html), [sqlite3_prepare()](https://sqlite.org/c3ref/prepare.html),
[sqlite3_prepare16()](https://sqlite.org/c3ref/prepare.html), [sqlite3_prepare16_v2()](https://sqlite.org/c3ref/prepare.html),
[sqlite3_exec()](https://sqlite.org/c3ref/exec.html), and [sqlite3_get_table()](https://sqlite.org/c3ref/free_table.html) accept
an SQL statement list (sql-stmt-list) which is a semicolon-separated
list of statements.

**Syntax diagram sql-stmt-list** (its words in drawing order; choices, optional parts and loops are visible only in the picture): `sql-stmt ;`

Each SQL statement in the statement list is an instance of the
following:

**Syntax diagram sql-stmt** (its words in drawing order; choices, optional parts and loops are visible only in the picture): `EXPLAIN QUERY PLAN alter-table-stmt analyze-stmt attach-stmt begin-stmt commit-stmt create-index-stmt create-table-stmt create-trigger-stmt create-view-stmt create-virtual-table-stmt delete-stmt delete-stmt-limited detach-stmt drop-index-stmt drop-table-stmt drop-trigger-stmt drop-view-stmt insert-stmt pragma-stmt reindex-stmt release-stmt rollback-stmt savepoint-stmt select-stmt update-stmt update-stmt-limited vacuum-stmt`
