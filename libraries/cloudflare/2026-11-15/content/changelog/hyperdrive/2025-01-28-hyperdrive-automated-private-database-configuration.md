---
title: Automatic configuration for private databases on Hyperdrive
description: Hyperdrive now automatically configures your Cloudflare Tunnel to connect to your private database.
source_url: https://developers.cloudflare.com/changelog/post/2025-01-28-hyperdrive-automated-private-database-configuration/
---

January 28, 2025

## Automatic configuration for private databases on Hyperdrive

[Hyperdrive](https://developers.cloudflare.com/hyperdrive/)

Hyperdrive now automatically configures your Cloudflare Tunnel to connect to your private database.

![Automatic configuration of Cloudflare Access and Service Token in the Cloudflare dashboard for Hyperdrive.](https://developers.cloudflare.com/cdn-cgi/image/onerror=redirect,width=1814,height=922,format=webp/_astro/hyperdrive-private-database-automatic-configuration.BT4_KLwW.png)

When creating a Hyperdrive configuration for a private database, you only need to provide your database credentials and set up a Cloudflare Tunnel within the private network where your database is accessible. Hyperdrive will automatically create the Cloudflare Access, Service Token, and Policies needed to secure and restrict your Cloudflare Tunnel to the Hyperdrive configuration.

To create a Hyperdrive for a private database, you can follow the [Hyperdrive documentation](https://developers.cloudflare.com/hyperdrive/configuration/connect-to-private-database/). You can still manually create the Cloudflare Access, Service Token, and Policies if you prefer.

This feature is available from the Cloudflare dashboard.
