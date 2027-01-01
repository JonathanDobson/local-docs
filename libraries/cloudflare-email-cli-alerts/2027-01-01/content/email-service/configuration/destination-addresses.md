---
title: Destination addresses
description: Add and verify the destination addresses that Email Routing forwards to and that Email Sending can send to on every plan.
source_url: https://developers.cloudflare.com/email-service/configuration/destination-addresses/
last_updated: 2026-11-30
---

# Destination addresses

A destination address is a verified email address in your account. Email Routing forwards messages to destination addresses, and Email Sending can send to them.

Destination addresses are shared at the account level and can be reused with any other domain in your account. Before you can create a [routing rule](https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/) that forwards to an email address, you must add and verify at least one destination address. Rules that send to a Worker or drop messages do not require a destination address.

## Send to destination addresses

You can send to verified destination addresses directly through the [REST API](https://developers.cloudflare.com/email-service/api/send-emails/rest-api/) or the [Workers binding](https://developers.cloudflare.com/email-service/api/send-emails/workers-api/), free of charge on any plan — including when only Email Routing is configured. From an onboarded [sending domain](https://developers.cloudflare.com/email-service/configuration/domains/), you can also send to them over [SMTP](https://developers.cloudflare.com/email-service/api/send-emails/smtp/). Sends to verified destination addresses do not count toward your monthly quota or daily sending limits.

On the Workers Free plan, Email Sending sends only to verified destination addresses. Refer to [Limits](https://developers.cloudflare.com/email-service/platform/limits/#verified-destination-addresses) and [Pricing](https://developers.cloudflare.com/email-service/platform/pricing/) for details.

## Add a destination address

1. Log in to the [Cloudflare dashboard ↗︎](https://dash.cloudflare.com/) and select your account.
2. Go to **Compute** > **Email Service** > **Email Routing** > **Destination Addresses**. [Go to **Email Routing** ↗](https://dash.cloudflare.com/?to=/:account/email-service/routing)
3. Under **Destination addresses**, enter the email address you want to use as a destination in the inline form and submit it.
4. Cloudflare sends a verification email to that address. Open the email and select **Verify email address** to activate it.

You must verify a destination address before you can create or update a forwarding routing rule that points to it. Requests that target an unverified destination address are rejected.

## Manage destination addresses

The **Destination Addresses** page lists every address on your account, including those pending verification. From this page you can resend a verification email or delete a destination address.

Note

Deleting a destination address automatically disables all routing rules that use that address as a destination.
