# DROP INDEX

**Syntax diagram drop-index-stmt** (its words in drawing order; choices, optional parts and loops are visible only in the picture): `DROP INDEX IF EXISTS schema-name . index-name`

The DROP INDEX statement removes an index added
with the [CREATE INDEX](lang_createindex.md) statement. The index is completely removed from
the disk. The only way to recover the index is to reenter the
appropriate [CREATE INDEX](lang_createindex.md) command.
