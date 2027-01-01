---
title: Manage Email Routing rules with Wrangler
description: Define the email addresses handled by a Worker and manage their Email Routing rules from Wrangler configuration.
source_url: https://developers.cloudflare.com/changelog/post/2026-09-04-email-routing-rules-wrangler/
last_updated: 2026-09-04
---

September 4, 2026

## Manage Email Routing rules with Wrangler

[Email Service](https://developers.cloudflare.com/email-service/) [Workers](https://developers.cloudflare.com/workers/)

You can now manage Email Routing rules that route emails to Workers from your Wrangler configuration. Add literal addresses or a catch-all address to the top-level `addresses` field:

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "invoice-handler",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-31",
  "addresses": [
    "invoice@yourdomain.com"
  ]
}
```

```toml
name = "invoice-handler"
main = "src/index.ts"
# Set this to today's date
compatibility_date = "2026-12-31"
addresses = ["invoice@yourdomain.com"]
```

When you run `wrangler deploy`, Wrangler creates rules for new addresses, updates existing rules managed by the Worker, and removes managed rules that are no longer in the configuration. Wrangler shows the planned changes and asks for confirmation before applying potentially destructive changes.

Email Routing rules created by Wrangler also appear in the dashboard but with an icon that identifies them.

![Email Routing rule created by Wrangler in dashboard](https://developers.cloudflare.com/cdn-cgi/image/onerror=redirect,width=2440,height=526,format=webp/_astro/wrangler-email-routing-rules-dash.BZQZlAJI.png)

Refer to [Configure rules with Wrangler](https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/#configure-rules-with-wrangler) for more information.
