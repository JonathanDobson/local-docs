---
title: Vitest integration
description: Run unit and integration tests for Cloudflare Workers inside the Workers runtime using the Vitest integration.
source_url: https://developers.cloudflare.com/workers/testing/vitest-integration/
last_updated: Aug 20, 2026
---

# Vitest integration

For most users, Cloudflare recommends using the Workers Vitest integration for unit testing Workers and [Pages Functions](https://developers.cloudflare.com/pages/functions/) projects. [Vitest ↗︎](https://vitest.dev/) is a popular JavaScript testing framework featuring a fast watch mode, Jest compatibility, and default TypeScript support. Cloudflare provides the `@cloudflare/vitest-plugin` Vite plugin, which runs your Vitest tests inside the Workers runtime.

The Workers Vitest integration:

- Supports both **unit tests** and **integration tests**.
- Provides direct access to Workers runtime APIs and bindings.
- Implements isolated per-test-file storage.
- Runs tests fully-locally using [Miniflare ↗︎](https://miniflare.dev/).
- Leverages Vitest's hot-module reloading for near instant reruns.
- Supports projects with multiple Workers.

[Write your first test](https://developers.cloudflare.com/workers/testing/vitest-integration/write-your-first-test/)

If you use `@cloudflare/vitest-pool-workers`, refer to [Migrate to Vitest plugin](https://developers.cloudflare.com/workers/testing/vitest-integration/migration-guides/migrate-to-vitest-plugin/).
