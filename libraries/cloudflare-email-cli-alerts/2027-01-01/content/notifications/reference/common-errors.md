---
title: Common errors
description: Troubleshoot common alert configuration errors.
source_url: https://developers.cloudflare.com/notifications/reference/common-errors/
last_updated: 2026-12-14
---

# Common errors

## Webhook test failed with status code 400 Bad Request

This error can occur when you try to configure a webhook that is not currently supported, such as setting up a PagerDuty webhook. Configure PagerDuty as an [Incident Management destination](https://developers.cloudflare.com/notifications/get-started/configure-pagerduty/), not as a webhook.

## Deleted users are still receiving alerts

When you remove a user from your account via **Manage Account** > **Members** in the Cloudflare dashboard, their email address is not removed from existing alerts. You need to remove their email address by [editing the alert](https://developers.cloudflare.com/notifications/get-started/#manage-alerts).
