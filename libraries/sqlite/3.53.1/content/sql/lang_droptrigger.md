# DROP TRIGGER

**Syntax diagram drop-trigger-stmt** (its words in drawing order; choices, optional parts and loops are visible only in the picture): `DROP TRIGGER IF EXISTS schema-name . trigger-name`

The DROP TRIGGER statement removes a trigger created by the
[CREATE TRIGGER](lang_createtrigger.md) statement. Once removed, the trigger definition is no
longer present in the [sqlite_schema](../tables-and-types/schematab.md) (or sqlite_temp_schema) table and is
not fired by any subsequent INSERT, UPDATE or DELETE statements.

Note that triggers are automatically dropped when the associated table is
dropped.
