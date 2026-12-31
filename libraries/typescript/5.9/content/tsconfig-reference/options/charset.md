---
display: "Charset"
oneline: "No longer supported. In early versions, manually set the text encoding for reading files."
---

In prior versions of TypeScript, this controlled what encoding was used when reading text files from disk.
Today, TypeScript assumes UTF-8 encoding, but will correctly detect UTF-16 (BE and LE) or UTF-8 BOMs.

## `charset`: default and values

- Default: `utf8`
- Type or allowed values: `string`
- Added in TypeScript 1.0
