---
title: Workers KV completes hybrid storage provider rollout for improved performance, fault-tolerance
description: Workers KV adds new storage providers on Cloudflare's infrastructure, delivering significant latency improvements with p95 latency reduced by 67% and p99 by 29%.
source_url: https://developers.cloudflare.com/changelog/post/2025-08-22-kv-performance-improvements/
---

August 22, 2025

## Workers KV completes hybrid storage provider rollout for improved performance, fault-tolerance

[KV](https://developers.cloudflare.com/kv/)

Workers KV has completed rolling out performance improvements across all KV namespaces, providing a significant latency reduction on read operations for all KV users. This is due to architectural changes to KV's underlying storage infrastructure, which introduces a new metadata later and substantially improves redundancy.

![Workers KV latency improvements showing P95 and P99 performance gains in Europe, Asia, Africa and Middle East regions as measured within KV's internal storage gateway worker.](https://developers.cloudflare.com/cdn-cgi/image/onerror=redirect,width=1486,height=796,format=webp/_astro/kv-hybrid-providers-performance-improvements.D6MBO22S.png)

#### Performance improvements

The new hybrid architecture delivers substantial latency reductions throughout Europe, Asia, Middle East, Africa regions. Over the past 2 weeks, we have observed the following:

- **p95 latency**: Reduced from \~150ms to \~50ms (67% decrease)
- **p99 latency**: Reduced from \~350ms to \~250ms (29% decrease)
