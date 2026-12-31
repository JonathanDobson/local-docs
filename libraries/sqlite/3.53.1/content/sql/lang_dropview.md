# DROP VIEW

**Syntax diagram drop-view-stmt** (its words in drawing order; choices, optional parts and loops are visible only in the picture): `DROP VIEW IF EXISTS schema-name . view-name`

The DROP VIEW statement removes a view created by the [CREATE VIEW](lang_createview.md)
statement. The view definition is removed from the database schema, but
no actual data in the underlying base tables is modified.

The view to drop is identified by the view-name and optional
schema-name specified as part of the DROP VIEW statement. This
reference is resolved using the standard procedure for [object resolution](lang_naming.md).

If the specified view cannot be found and the IF EXISTS clause is not
present, it is an error. If the specified view cannot be found and an IF
EXISTS clause is present in the DROP VIEW statement, then the statement
is a no-op.
