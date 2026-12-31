# Features Of SQLite

- [Transactions](../transactions-and-files/transactional.md)
  are atomic, consistent, isolated, and durable (ACID)
  even after system crashes and power failures.
- [Zero-configuration](zeroconf.md)
  - no setup or administration needed.
- [Full-featured SQL](https://sqlite.org/fullsql.html) implementation
  with advanced capabilities like [partial indexes](../tables-and-types/partialindex.md),
  [indexes on expressions](../tables-and-types/expridx.md), [JSON](../sql/json1.md),
  [common table expressions](../sql/lang_with.md), and [window functions](../sql/windowfunctions.md).
  ([Omitted features](https://sqlite.org/omitted.html))
- A complete database is stored in a
  [single cross-platform disk file](https://sqlite.org/onefile.html).
  Great for use as an [application file format](https://sqlite.org/appfileformat.html).
- Supports terabyte-sized databases and gigabyte-sized strings
  and blobs. (See [limits.html](../settings-and-errors/limits.md).)
- Small code [footprint](https://sqlite.org/footprint.html):
  less than 900KiB fully configured or much less
  with optional features omitted.
- Simple, easy to use [API](https://sqlite.org/cintro.html).
- Fast: In some cases, SQLite is
  [faster than direct filesystem I/O](../performance/fasterthanfs.md)
- Written in ANSI-C. [TCL bindings](https://sqlite.org/tclsqlite.html) included.
  Bindings for dozens of other languages available separately.
- Well-commented source code with
  [100% branch test coverage](https://sqlite.org/testing.html#coverage).
- Available as a
  [single ANSI-C source-code file](https://sqlite.org/amalgamation.html)
  that is [easy to compile](https://sqlite.org/howtocompile.html) and hence is easy
  to add into a larger project.
- [Self-contained](https://sqlite.org/selfcontained.html):
  no external dependencies.
- Cross-platform: Android, *BSD, iOS, Linux, Mac, Solaris, VxWorks,
  and Windows (Win32, WinCE, WinRT)
  are supported out of the box. Easy to port to other systems.
- Sources are in the [public domain](https://sqlite.org/copyright.html).
  Use for any purpose.
- Comes with a standalone [command-line interface](cli.md)
  (CLI) client that can be used to administer SQLite databases.

### Suggested Uses For SQLite:

- **Database For The Internet Of Things.**
  SQLite is a popular choice for the database engine in cellphones,
  PDAs, MP3 players, set-top boxes, and other electronic gadgets.
  SQLite has a small code footprint, makes efficient use of memory,
  disk space, and disk bandwidth, is highly reliable, and requires
  no maintenance from a Database Administrator.
- **Application File Format.**
  Rather than using fopen() to write XML, JSON, CSV,
  or some proprietary format into
  disk files used by your application, use an SQLite database.
  You'll avoid having to write and troubleshoot a parser, your data
  will be more easily accessible and cross-platform, and your updates
  will be transactional. ([more...](https://sqlite.org/appfileformat.html))
- **Website Database.**
  Because it requires no configuration and stores information in ordinary
  disk files, SQLite is a popular choice as the database to back small
  to medium-sized websites.
- **Stand-in For An Enterprise RDBMS.**
  SQLite is often used as a surrogate for an enterprise RDBMS for
  demonstration purposes or for testing. SQLite is fast and requires
  no setup, which takes a lot of the hassle out of testing and which
  makes demos perky and easy to launch.
- [More suggestions...](https://sqlite.org/./whentouse.html)
