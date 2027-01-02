---
title: Alert history
description: View a log of sent alerts.
source_url: https://developers.cloudflare.com/notifications/notification-history/
last_updated: 2026-10-02
---

# Alert history

Alert history is a log of alerts that have been sent to your account. Each record includes the alert itself, when it was sent, and who it was delivered to.

## Access alert history

You can access alert history [via the Cloudflare API](https://developers.cloudflare.com/api/resources/alerting/subresources/history/methods/list/). Use `GET` to retrieve history records for alerts sent to an account. Records are available for the last 30 or 90 days depending on your plan.

Syntax:

```txt
GET accounts/{account_id}/alerting/v3/history
```

Example:

```bash
curl "https://api.cloudflare.com/client/v4/accounts/{account_id}/alerting/v3/history?page=1&per_page=25" \
--header "Authorization: Bearer <API_TOKEN>"
```

## Availability

Alert history is available on all plans. Retention depends on your plan:

- **Free, Pro, and Business**: 30 days.
- **Enterprise**: 90 days.

Note

Alert history is not available for events before 2021-10-11.
