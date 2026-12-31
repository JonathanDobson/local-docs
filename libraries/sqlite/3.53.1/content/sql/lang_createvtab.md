# CREATE VIRTUAL TABLE

**Syntax diagram create-virtual-table-stmt** (its words in drawing order; choices, optional parts and loops are visible only in the picture): `CREATE VIRTUAL TABLE IF NOT EXISTS schema-name . table-name USING module-name ( module-argument ) ,`

A [virtual table](https://sqlite.org/vtab.html) is an interface to an external storage or computation
engine that appears to be a table but does not actually store information
in the database file.

In general, you can do anything with a [virtual table](https://sqlite.org/vtab.html) that can be done
with an ordinary table, except that you cannot create indices or triggers on a
virtual table. Some virtual table implementations might impose additional
restrictions. For example, many virtual tables are read-only.

The module-name is the name of an object that implements
the virtual table. The module-name must be registered with
the SQLite database connection using
[sqlite3_create_module()](https://sqlite.org/c3ref/create_module.html) or [sqlite3_create_module_v2()](https://sqlite.org/c3ref/create_module.html)
prior to issuing the CREATE VIRTUAL TABLE statement.
The module takes zero or more comma-separated arguments.
The arguments can be just about any text as long as it has balanced
parentheses. The argument syntax is sufficiently general that the
arguments can be made to appear as [column definitions](lang_createtable.md) in a traditional
[CREATE TABLE](lang_createtable.md) statement.
SQLite passes the module arguments directly
to the [xCreate](https://sqlite.org/vtab.html#xcreate) and [xConnect](https://sqlite.org/vtab.html#xconnect) methods of the module implementation
without any interpretation. It is the responsibility
of the module implementation to parse and interpret its own arguments.

A virtual table is destroyed using the ordinary
[DROP TABLE](lang_droptable.md) statement. There is no
DROP VIRTUAL TABLE statement.
