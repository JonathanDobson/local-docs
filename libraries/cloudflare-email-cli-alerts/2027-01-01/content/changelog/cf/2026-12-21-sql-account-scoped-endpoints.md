---
title: CLI SQL commands use account-scoped endpoints
description: cf sql query and cf sql datasets now call the account-scoped SQL API endpoints and use your configured account, deprecating --scope-account and removing --account-tag.
source_url: https://developers.cloudflare.com/changelog/post/2026-12-21-sql-account-scoped-endpoints/
last_updated: 2026-12-21
---

# CLI SQL commands use account-scoped endpoints

December 21, 2026

## CLI SQL commands use account-scoped endpoints

[Analytics](https://developers.cloudflare.com/analytics/) [Cloudflare CLI](https://developers.cloudflare.com/cf/)

The Cloudflare CLI now calls the account-scoped SQL API endpoints for `cf sql query` and `cf sql datasets`:

- `POST /accounts/<ACCOUNT_TAG>/analytics/sql`
- `GET /accounts/<ACCOUNT_TAG>/analytics/sql/introspection`

Both commands use your configured account, resolved the same way as other account-scoped CLI commands. To target a different account for one invocation, set `CLOUDFLARE_ACCOUNT_ID`:

```sh
CLOUDFLARE_ACCOUNT_ID="<ACCOUNT_TAG>" cf sql datasets
```

The `--account-tag` flag on `cf sql datasets` is removed. The `--scope-account` flag on `cf sql query` is deprecated. It no longer selects the account and must match the resolved account when supplied. Update scripts to use the configured account instead. A zone-scoped query with `--scope-zone` now also requires the resolved account to own that zone.

The legacy `/analytics/sql` and `/analytics/sql/introspection` endpoints are deprecated but continue to work. The `--include-custom-attributes` flag is also deprecated. Use `--include-attributes` instead.

For more information, refer to [Get started with the SQL API](https://developers.cloudflare.com/analytics/sql-api/get-started/) and [Discover datasets](https://developers.cloudflare.com/analytics/sql-api/datasets/#discover-datasets).
