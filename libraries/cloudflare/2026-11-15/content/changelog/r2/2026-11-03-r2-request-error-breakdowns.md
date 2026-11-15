---
title: Request metrics breakdown by region and HTTP error code
description: Compare regional request activity and errors by status code.
source_url: https://developers.cloudflare.com/changelog/post/2026-11-03-r2-request-error-breakdowns/
---

November 3, 2026

## Request metrics breakdown by region and HTTP error code

[R2](https://developers.cloudflare.com/r2/)

You can now compare regional activity and errors by HTTP status code on the **Metrics** page for a R2 bucket in the Cloudflare dashboard.

[Go to **Bucket metrics** ↗](https://dash.cloudflare.com/?to=/:account/r2/:bucket/metrics)

#### Compare regions

Use **Request Distribution by Region** to compare request activity and filter by writes, reads, errors, or rate-limited errors (`429`).

![R2 request distribution showing a globe, a list of regions, and the Writes filter](https://developers.cloudflare.com/cdn-cgi/image/onerror=redirect,width=694,height=393,format=webp/_astro/r2-request-by-region.BQ0LDA6k.png)

#### Inspect errors

Use **Errors by Status Code** to compare error counts and trends.

![R2 error counts and time series grouped by HTTP status code](https://developers.cloudflare.com/cdn-cgi/image/onerror=redirect,width=699,height=420,format=webp/_astro/r2-error-by-status-code.B_Ekowx8.png)

To troubleshoot errors, refer to the [R2 error code reference](https://developers.cloudflare.com/r2/api/error-codes/#error-code-reference).
