---
title: Rotate secret key
description: Rotate your Turnstile secret key for security or key compromise.
source_url: https://developers.cloudflare.com/turnstile/troubleshooting/rotate-secret-key/
last_updated: Apr 16, 2026
---

# Rotate secret key

You can rotate the secret key using the following steps:

1. In the Cloudflare dashboard, go to the **Turnstile** page. [Go to **Turnstile** ↗](https://dash.cloudflare.com/?to=/:account/turnstile)
2. [Create a new Turnstile widget](https://developers.cloudflare.com/turnstile/get-started/).
3. In the widget overview, select **Settings** > **Rotate Secret Key**.
4. Configure your website to use the new secret key.

The rotation occurs over the course of two hours. During this time, both the old secret key and the new secret key are valid. This allows you to swap the secret key while avoiding any issues with your website.
