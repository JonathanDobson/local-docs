---
title: Set breakpoints and debug your Workers tests with @cloudflare/vitest-pool-workers
description: You can now debug your workers tests with the Workers <> Vitest integration
source_url: https://developers.cloudflare.com/changelog/post/2025-03-14-breakpoint-debugging-with-vitest/
---

March 13, 2025

## Set breakpoints and debug your Workers tests with @cloudflare/vitest-pool-workers

[Workers](https://developers.cloudflare.com/workers/)

You can now debug your Workers tests with our [Vitest integration](https://developers.cloudflare.com/workers/testing/vitest-integration/) by running the following command:

```sh
vitest --inspect --no-file-parallelism
```

Attach a debugger to the port 9229 and you can start stepping through your Workers tests. This is available with `@cloudflare/vitest-pool-workers` v0.7.5 or later.

Learn more in our [documentation](https://developers.cloudflare.com/workers/testing/vitest-integration/debugging/).
