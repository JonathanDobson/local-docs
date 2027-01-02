---
title: Email sending
description: Advanced patterns and examples for sending transactional emails with Email Service.
source_url: https://developers.cloudflare.com/email-service/examples/email-sending/
last_updated: 2026-06-09
---

# Email sending

Advanced patterns and examples for sending emails with Cloudflare Email Service. Most examples use the [Workers binding](https://developers.cloudflare.com/email-service/api/send-emails/workers-api/); the same [`EmailMessageBuilder`](https://developers.cloudflare.com/email-service/api/send-emails/workers-api/#send-method) fields (`to`, `from`, `subject`, `html`, `text`, `cc`, `bcc`, `replyTo`, `attachments`, `headers`) apply to the [REST API](https://developers.cloudflare.com/email-service/api/send-emails/rest-api/) as JSON in your HTTP request body. The [Send email over SMTP](https://developers.cloudflare.com/email-service/examples/email-sending/smtp/) example covers sending over SMTP from several languages and clients.

- [Specify recipients](https://developers.cloudflare.com/email-service/examples/email-sending/recipients/)
- [User signup flow](https://developers.cloudflare.com/email-service/examples/email-sending/signup-flow/)
- [Email a login link](https://developers.cloudflare.com/email-service/examples/email-sending/magic-link/)
- [Email attachments](https://developers.cloudflare.com/email-service/examples/email-sending/email-attachments/)
- [Send email over SMTP](https://developers.cloudflare.com/email-service/examples/email-sending/smtp/)
- [Sync recipient records](https://developers.cloudflare.com/email-service/examples/email-sending/sync-recipient-records/)
