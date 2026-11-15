---
title: Static prerendering support for TanStack Start
description: TanStack Start apps can now prerender routes to static HTML at build time using the Cloudflare Vite plugin.
source_url: https://developers.cloudflare.com/changelog/post/2025-12-19-tanstack-start-prerendering/
---

December 19, 2025

## Static prerendering support for TanStack Start

[Workers](https://developers.cloudflare.com/workers/)

[TanStack Start ↗︎](https://tanstack.com/start/) apps can now prerender routes to static HTML at build time with access to build time environment variables and bindings, and serve them as [static assets](https://developers.cloudflare.com/workers/static-assets/). To enable prerendering, configure the `prerender` option of the TanStack Start plugin in your Vite config:

*vite.config.tsts*

```ts
import { defineConfig } from "vite";
import { cloudflare } from "@cloudflare/vite-plugin";
import { tanstackStart } from "@tanstack/react-start/plugin/vite";

export default defineConfig({
  plugins: [
    cloudflare({ viteEnvironment: { name: "ssr" } }),
    tanstackStart({
      prerender: {
        enabled: true,
      },
    }),
  ],
});
```

This feature requires `@tanstack/react-start` v1.138.0 or later. See the [TanStack Start framework guide](https://developers.cloudflare.com/workers/framework-guides/web-apps/tanstack-start/#static-prerendering) for more details.
