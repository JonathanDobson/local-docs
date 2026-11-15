---
title: Send npm package dependency metadata with Worker uploads
description: Wrangler now collects npm dependency information at deploy time and includes it in upload metadata for supply chain visibility.
source_url: https://developers.cloudflare.com/changelog/post/2026-07-07-wrangler-deploy-upload-dependencies-metadata/
---

July 9, 2026

## Send npm package dependency metadata with Worker uploads

[Workers](https://developers.cloudflare.com/workers/)

Wrangler now collects npm package dependency information from your project's `package.json` during [`wrangler deploy`](https://developers.cloudflare.com/workers/wrangler/commands/general/#deploy) and [`wrangler versions upload`](https://developers.cloudflare.com/workers/wrangler/commands/general/#upload), and includes it in the upload metadata sent to the Cloudflare API. This data, each dependency's name, declared version range, and exact installed version, enables dependency analytics and future supply chain security features such as vulnerability alerting.

To opt out, set [`dependencies_instrumentation.enabled`](https://developers.cloudflare.com/workers/wrangler/configuration/#top-level-only-keys) to `false` in your Wrangler configuration file:

```jsonc
{
	"dependencies_instrumentation": {
		"enabled": false
	}
}
```

```toml
[dependencies_instrumentation]
enabled = false
```

For more details, refer to [Wrangler configuration](https://developers.cloudflare.com/workers/wrangler/configuration/#top-level-only-keys).
