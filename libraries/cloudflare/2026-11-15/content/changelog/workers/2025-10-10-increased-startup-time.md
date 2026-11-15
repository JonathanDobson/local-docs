---
title: Worker startup time limit increased to 1 second
description: Worker startup time limit has been increased from 400 ms to 1s
source_url: https://developers.cloudflare.com/changelog/post/2025-10-10-increased-startup-time/
---

October 10, 2025

## Worker startup time limit increased to 1 second

[Workers](https://developers.cloudflare.com/workers/)

You can now upload a Worker that takes up 1 second to parse and execute its global scope. Previously, startup time was limited to 400 ms.

This allows you to run Workers that import more complex packages and execute more code prior to requests being handled.

For more information, see the documentation on [Workers startup limits](https://developers.cloudflare.com/workers/platform/limits/#worker-startup-time).
