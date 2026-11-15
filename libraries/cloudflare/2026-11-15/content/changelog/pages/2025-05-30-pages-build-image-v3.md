---
title: Cloudflare Pages builds now provide Node.js v22 by default
description: A new V3 build image for Cloudflare Pages includes Node.js v22 as the default version
source_url: https://developers.cloudflare.com/changelog/post/2025-05-30-pages-build-image-v3/
---

May 30, 2025

## Cloudflare Pages builds now provide Node.js v22 by default

[Pages](https://developers.cloudflare.com/pages/)

When you use the built-in build system that is part of [Cloudflare Pages](https://developers.cloudflare.com/pages/), the [Build Image](https://developers.cloudflare.com/pages/configuration/build-image/) now includes Node.js v22. Previously, Node.js v18 was provided by default, and Node.js v18 is now end-of-life (EOL).

If you are creating a new Pages project, the new V3 build image that includes Node.js v22 will be used by default. If you have an existing Pages project, you can update to the latest build image by navigating to Settings > Build & deployments > Build system version in the Cloudflare dashboard for a specific Pages project.

Note that you can always specify a particular version of Node.js or other built-in dependencies by [setting an environment variable](https://developers.cloudflare.com/pages/configuration/build-image/#override-default-versions).

For more, refer to the [developer docs for Cloudflare Pages builds](https://developers.cloudflare.com/pages/configuration/build-image)
