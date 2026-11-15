---
title: Worker version rollback limit increased from 10 to 100
description: Workers can now be deployed and rolled back to their most recent 100 versions, up from the previous limit of 10.
source_url: https://developers.cloudflare.com/changelog/post/2025-09-11-increased-version-rollback-limit/
---

September 11, 2025

## Worker version rollback limit increased from 10 to 100

[Workers](https://developers.cloudflare.com/workers/)

The number of recent versions available for a Worker rollback has been increased from 10 to 100.

This allows you to:

- Promote any of the 100 most recent versions to be the active deployment.
- Split traffic using [gradual deployments](https://developers.cloudflare.com/workers/versions-and-deployments/gradual-deployments/) between your latest code and any of the 100 most recent versions.

You can do this through the Cloudflare dashboard or with [Wrangler's rollback command](https://developers.cloudflare.com/workers/wrangler/commands/general/#rollback)

Learn more about [versioned deployments](https://developers.cloudflare.com/workers/versions-and-deployments/) and [rollbacks](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/).
