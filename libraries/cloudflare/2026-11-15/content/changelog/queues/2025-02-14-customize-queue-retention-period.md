---
title: Customize queue message retention periods
description: Customize the retention period for a queue, from a minimum of 60 seconds to a maximum of 14 days.
source_url: https://developers.cloudflare.com/changelog/post/2025-02-14-customize-queue-retention-period/
---

February 14, 2025

## Customize queue message retention periods

[Queues](https://developers.cloudflare.com/queues/)

You can now customize a queue's message retention period, from a minimum of 60 seconds to a maximum of 14 days. Previously, it was fixed to the default of 4 days.

![Customize a queue's message retention period](https://developers.cloudflare.com/cdn-cgi/image/onerror=redirect,width=1898,height=986,format=webp/_astro/customize-retention-period.CpK7s10q.png)

You can customize the retention period on the settings page for your queue, or using Wrangler:

*Update message retention periodbash*

```bash
$ wrangler queues update my-queue --message-retention-period-secs 600
```

This feature is available on all new and existing queues. If you haven't used Cloudflare Queues before, [get started with the Cloudflare Queues guide](https://developers.cloudflare.com/queues/get-started).
