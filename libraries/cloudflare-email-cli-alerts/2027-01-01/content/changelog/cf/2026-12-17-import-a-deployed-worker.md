---
title: Import a deployed Worker with the Cloudflare CLI
description: Use cf init --from-worker to download a deployed Worker into a local project with cloudflare.config.ts.
source_url: https://developers.cloudflare.com/changelog/post/2026-12-17-import-a-deployed-worker/
last_updated: 2026-12-17
---

# Import a deployed Worker with the Cloudflare CLI

December 17, 2026

## Import a deployed Worker with the Cloudflare CLI

[Workers](https://developers.cloudflare.com/workers/) [Cloudflare CLI](https://developers.cloudflare.com/cf/)

Use `cf init --from-worker` to start a local project from a deployed Worker. The Cloudflare CLI downloads the active version's code and generates a `cloudflare.config.ts` file without modifying the deployed Worker.

```sh
cf init --from-worker my-worker
```

By default, the command creates a directory named after the Worker. To use a different new or empty directory, run `cf init ./local-project --from-worker my-worker`.

The import requires a single active ES module version. It does not support Python Workers, static assets, container-backed Durable Objects, or Node.js compatibility v1. It does not download secret values or data from linked resources.

For next steps, refer to [Develop, build, and deploy with the Cloudflare CLI](https://developers.cloudflare.com/cf/projects/).
