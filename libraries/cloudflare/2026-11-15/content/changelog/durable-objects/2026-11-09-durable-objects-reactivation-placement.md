---
title: Improved Durable Object Startup Placement
description: Cloudflare has improved Durable Object placement after inactivity, which can reduce cold starts for SQLite-backed Durable Objects.
source_url: https://developers.cloudflare.com/changelog/post/2026-11-09-durable-objects-reactivation-placement/
---

November 9, 2026

## Improved Durable Object Startup Placement

[Durable Objects](https://developers.cloudflare.com/durable-objects/)

Cloudflare has improved how it chooses where to start a Durable Object after the object has been inactive.

Reactivated Durable Objects now start on the machine that last ran them whenever possible, so their data doesn't need to be loaded again.

This can make cold starts less frequent for SQLite-backed Durable Objects that are reactivated soon after going idle. Actual results depend on your workload and traffic patterns.

The change is live in all regions. No action is needed by customers to see benefits from this change.

To learn more about how Durable Objects are placed, refer to [Data location](https://developers.cloudflare.com/durable-objects/reference/data-location/).
