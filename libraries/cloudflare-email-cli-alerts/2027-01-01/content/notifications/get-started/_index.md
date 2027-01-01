---
title: Configure alerts
description: Set up monitors and platform notifications via email, webhooks, or PagerDuty.
source_url: https://developers.cloudflare.com/notifications/get-started/
last_updated: 2026-11-16
---

# Configure alerts

This guide covers permissions, management, and delivery configuration for alerts. To create alerts, refer to [Monitors](https://developers.cloudflare.com/notifications/monitors/) or [Platform Notifications](https://developers.cloudflare.com/notifications/notification-available/).

[Go to **Alerts** ↗](https://dash.cloudflare.com/?to=/:account/notifications)

## Permissions

To create an alert, you need one of the following:

- **Super Administrator** or **Administrator** role in the dashboard
- An API token with the [Notifications Read/Write permission](https://developers.cloudflare.com/fundamentals/api/reference/permissions/)

Some alert types are only available on Professional, Business, or Enterprise plans, or require a specific Cloudflare product.

## Manage alerts

Once created, each alert has an action menu (⋯) with the following options:

- **Edit**: modify the alert name, delivery destinations, or configuration.
- **Disable / Enable**: toggle the alert on or off.
- **Test**: send a test alert with sample data to verify delivery.
- **Mute**: temporarily suppress the alert for a preset duration (**1h**, **12h**, **24h**) or a custom time range. Muted alerts still appear in [Alert history](https://developers.cloudflare.com/notifications/notification-history/) and are marked as silenced.
- **Delete**: permanently remove the alert.

## Manage destinations

Destinations define where your alerts are delivered. You can manage all destinations from **Alerts** > **Destinations**.

## Manage silences

You can view, edit, or delete existing silences from **Alerts** > **Silences**.

[Go to **Alerts** ↗](https://dash.cloudflare.com/?to=/:account/notifications)
