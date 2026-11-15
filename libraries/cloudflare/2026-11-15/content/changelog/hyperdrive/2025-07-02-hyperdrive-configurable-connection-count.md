---
title: Hyperdrive now supports configuring the amount of database connections
description: Hyperdrive configurations can now be set to use a specific number of connections to your origin database.
source_url: https://developers.cloudflare.com/changelog/post/2025-07-02-hyperdrive-configurable-connection-count/
---

July 3, 2025

## Hyperdrive now supports configuring the amount of database connections

[Hyperdrive](https://developers.cloudflare.com/hyperdrive/)

You can now specify the number of connections your Hyperdrive configuration uses to connect to your origin database.

All configurations have a minimum of 5 connections. The maximum connection count for a Hyperdrive configuration depends on the [Hyperdrive limits of your Workers plan](https://developers.cloudflare.com/hyperdrive/platform/limits/).

This feature allows you to right-size your connection pool based on your database capacity and application requirements. You can configure connection counts through the Cloudflare dashboard or API.

Refer to the [Hyperdrive configuration documentation](https://developers.cloudflare.com/hyperdrive/concepts/connection-pooling/) for more information.
