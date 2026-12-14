---
title: R2 bandwidth usage metrics
description: View upload and download bandwidth usage across your buckets.
source_url: https://developers.cloudflare.com/changelog/post/2026-09-24-r2-bandwidth-metrics/
---

September 24, 2026

## R2 bandwidth usage metrics

[R2](https://developers.cloudflare.com/r2/)

New [R2](https://developers.cloudflare.com/r2/) product-level **Metrics** page in the Cloudflare dashboard shows bandwidth usage. You can view usage across all buckets or per bucket.

[Go to **R2 Metrics** ↗](https://dash.cloudflare.com/?to=/:account/r2/metrics) ![R2 upload and download throughput across all buckets over 24 hours](https://developers.cloudflare.com/cdn-cgi/image/onerror=redirect,width=1443,height=747,format=webp/_astro/r2-bandwidth-metrics.9lTC-zY2.png)

Bandwidth throughput is split by object upload and download. The [GraphQL Analytics API](https://developers.cloudflare.com/analytics/graphql-api/) exposes the same bandwidth usage metrics that power the dashboard for your queries and analytics.

For more information, refer to [R2 metrics and analytics](https://developers.cloudflare.com/r2/platform/metrics-analytics/).
