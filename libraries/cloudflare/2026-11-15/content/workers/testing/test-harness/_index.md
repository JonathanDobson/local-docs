---
title: Integration test harness
description: Write integration tests for Cloudflare Workers with the createTestHarness API in Wrangler.
source_url: https://developers.cloudflare.com/workers/testing/test-harness/
last_updated: Jul 27, 2026
---

# Integration test harness

[`createTestHarness()`](https://developers.cloudflare.com/workers/wrangler/api/#createtestharness) is a Wrangler API for integration testing from any Node.js test runner. It runs one or more Workers from [Wrangler](https://developers.cloudflare.com/workers/wrangler/) projects or Vite projects that use the [Cloudflare Vite plugin](https://developers.cloudflare.com/workers/vite-plugin/).

[Get started](https://developers.cloudflare.com/workers/testing/test-harness/get-started/) [View complete example](https://github.com/cloudflare/workers-sdk/tree/main/fixtures/create-test-harness-example)

## Features

- Runs production build output from Wrangler or the Cloudflare Vite plugin
- Dispatches requests and events to one or more Workers
- Provides access to bindings and local storage from tests
- Captures logs and diagnostic output from the Workers runtime

## Guides

### [Configure the test harness](https://developers.cloudflare.com/workers/testing/test-harness/configure/)

Configure Workers, test values, lifecycle hooks, and failure diagnostics.

### [Prepare test state](https://developers.cloudflare.com/workers/testing/test-harness/prepare-test-state/)

Seed storage, mock outbound requests, and replace bindings.

### [Interact with Workers](https://developers.cloudflare.com/workers/testing/test-harness/interact-with-workers/)

Test routes, dispatch events, control Workflows, and assert logs.

### [Integrations](https://developers.cloudflare.com/workers/testing/test-harness/integrations/)

Use the test harness with MSW and Playwright.
