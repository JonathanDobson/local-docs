# DETACH

**Syntax diagram detach-stmt** (its words in drawing order; choices, optional parts and loops are visible only in the picture): `DETACH DATABASE schema-name`

This statement detaches an additional database connection previously
attached using the [ATTACH](lang_attach.md) statement.
When not in [shared cache mode](../transactions-and-files/sharedcache.md),
it is possible to have the same database file attached multiple times using
different names, and detaching one connection to a file will leave the
others intact.

In [shared cache mode](../transactions-and-files/sharedcache.md), attempting to attach the same database file more
than once results in an error.
