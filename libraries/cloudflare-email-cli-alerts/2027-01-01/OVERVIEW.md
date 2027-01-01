# Cloudflare Email Service, cf CLI, Health Checks and Alerts (snapshot 2027-01-01)

Pages from developers.cloudflare.com that the `cloudflare` set (snapshot 2026-11-15) does not have, fetched on 2027-01-01.
For Workers, Wrangler, D1, KV, R2, cron triggers and the other products, use the `cloudflare` set.
Licence: CC BY 4.0, © Cloudflare, Inc. Every page carries its `source_url` and `last_updated`.

## Layout

`content/` follows the site's URLs. A page with pages below it is `_index.md`.

- `email-service/` — sending (**Email Sending**) and receiving (**Email Routing**) email.
- `cf/` — the Cloudflare CLI `cf`, and moving from Wrangler.
- `health-checks/`, `smart-shield/configuration/health-checks/` — checking whether a server is up.
- `notifications/` — alerts by email, webhook or PagerDuty. The site now calls this **Alerts**.
- `changelog/` — dated posts for `cf`, `email-service` and `notifications`.

## Where to look for…

| Task | File (in `content/`) |
|---|---|
| Send an email from a Worker | `email-service/get-started/send-emails.md`, `email-service/api/send-emails/workers-api.md` |
| The `send_email` binding and its limits on addresses | `email-service/configuration/send-bindings.md` |
| Error codes (`E_…`) | `email-service/api/send-emails/workers-api.md`, section "Error codes" |
| Onboard a domain, DNS records | `email-service/configuration/domains.md` |
| Verify your own address as a destination | `email-service/configuration/destination-addresses.md` |
| Limits and prices | `email-service/platform/limits.md`, `email-service/platform/pricing.md` |
| Receive or forward email, `email()` handler | `email-service/get-started/route-emails.md`, `email-service/api/route-emails/email-handler.md` |
| Test email locally | `email-service/observability/local-development/` |
| What `cf` is, install, sign in | `cf/_index.md`, `cf/get-started/_index.md` |
| `cf` or Wrangler, and when to move | `cf/wrangler/_index.md`, `cf/wrangler/migrate.md` |
| The `cf` command for a Wrangler command | `cf/wrangler/reference.md` |
| `cloudflare.config.ts` | `cf/projects/cloudflare-config.md`, `cf/projects/config-explorer.md` |
| Health Checks: plans, setup | `health-checks/_index.md`, `health-checks/get-started.md` |
| Every alert and the plan it needs | `notifications/notification-available.md` ("Included with") |
| Your own alerts from a query | `notifications/monitors.md` |

## Which plan

- **Email to your own verified address:** free on every plan, and not counted in quotas. Sending to anyone else needs Workers Paid
  (3,000 emails a month included, then $0.35 per 1,000).
- **The sender's domain** must be onboarded to Email Service. Domains with only Email Routing can still send to verified
  addresses; the docs call that a legacy path.
- **Health Checks:** not on the Free plan (0 checks). Pro 10, Business 50, Enterprise 1,000. Its alert also needs Pro or higher.
- **Origin Error Rate Alert:** Enterprise only.
- **Alerts by email or webhook:** all plans. PagerDuty: Business and higher. What you can be alerted about depends on the plan.
- The docs have no ready recipe for "tell me when my site is down" on the Free plan.

## Version notes

- `cf` 1.0 became generally available on 2026-12-08, and that post calls it the recommended default CLI for new and existing
  projects. It reads `cloudflare.config.ts`, not `wrangler.jsonc`; `cf migrate` converts a project.
- Email Sending on the Workers Free plan dates from 2026-11-24. Older pages in other sets may say it needs a paid plan.
- Monitors (your own alerts) were announced as a beta on 2026-10-02.

## Search tips

- "Destination address" = a verified address in your account. "Sending domain" = a domain onboarded to Email Sending.
- Email Security is another product and is not here.
