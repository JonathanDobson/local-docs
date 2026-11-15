---
title: Serve a Worker's static assets from a URL path like /blog/
description: Set assets.base_path to serve Workers Static Assets from a URL path prefix without moving your files into a matching directory.
source_url: https://developers.cloudflare.com/changelog/post/2026-11-11-static-assets-base-path/
---

November 11, 2026

## Serve a Worker's static assets from a URL path like /blog/

[Workers](https://developers.cloudflare.com/workers/) [Cloudflare CLI](https://developers.cloudflare.com/cf/)

You can now serve your Worker's [static assets](https://developers.cloudflare.com/workers/static-assets/) from a URL path prefix, such as `example.com/blog/`, without changing your build output.

Previously, to serve assets from `/blog/`, you had to nest your files in a matching `blog` directory. Now, set `assets.base_path` in your Wrangler configuration file, or `worker.assets.basePath` in [`cloudflare.config.ts`](https://developers.cloudflare.com/cf/projects/cloudflare-config/), and keep your files at the root of your asset directory.

Use [Wrangler 4.148.0 ↗︎](https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.148.0) or later. With `cloudflare.config.ts`, use [`cf` 1.0.0-beta.13 ↗︎](https://github.com/cloudflare/cf/releases/tag/cf%401.0.0-beta.13) or later.

For example, this configuration serves your built assets from `/blog/`:

The following content appears twice: first for the Cloudflare CLI (`cf`), then for Wrangler. Use `cf` for new projects. In an existing project, use the CLI that the project already uses.

Cloudflare CLI

*cloudflare.config.tsts*

```ts
import { defineConfig } from "cf/config";

export default defineConfig({
worker: {
  name: "blog",
  // Set this to today's date
  compatibilityDate: "2026-11-14",
  assets: {
    basePath: "/blog",
  },
},
});
```

Wrangler

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "assets": {
    "directory": "./dist",
    "base_path": "/blog"
  }
}
```

```toml
[assets]
directory = "./dist"
base_path = "/blog"
```

Requests to `/blog/` serve `dist/index.html`, and requests to `/blog/posts/post1` serve `dist/posts/post1.html`. Requests outside `/blog/` do not match your static assets and run your Worker, if it has one.

Paths in `_headers`, `_redirects`, and `run_worker_first` use the full public path, including `/blog`. If you build with the [Cloudflare Vite plugin](https://developers.cloudflare.com/workers/vite-plugin/), also set Vite's `base` option to `/blog/`.

For more information, refer to [Serving a subdirectory](https://developers.cloudflare.com/workers/static-assets/routing/advanced/serving-a-subdirectory/).
