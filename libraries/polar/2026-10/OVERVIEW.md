# Polar (API version 2026-10)

Polar sells digital products for you as merchant of record: it is the seller on record, and handles sales tax. This set is the
docs folder of `polarsource/polar` (main, d042fbe5, 2026-12-30) and the OpenAPI spec for API version `2026-10`.

## Layout
- `content/quickstart/`, `content/concepts/`: products, checkout, customers, orders.
- `content/features/`: checkout, pricing models, usage-based billing, subscriptions, refunds, disputes, customer portal, benefits, finance (payouts).
- `content/integrate/`: tokens, sandbox, webhooks, SDKs and framework adapters, CLI, MCP server.
- `content/guides/`: Next.js, Laravel, Encore. `content/agents/`: using Polar from AI agents.
- `content/merchant-of-record/`: fees, countries, acceptable use, account reviews.
- `content/release-notes/`: `api.mdx` (API changes per version), `recent.mdx` (product updates).
- `content/snippets/`: text that other pages import. If a page has only an `import`, read the snippet.
- `api/endpoints/`: one page per kind of object. `api/schemas.md`: every field. `api/2026-10.openapi.json`: the spec.

## Where to look for
| Task | File |
|---|---|
| Start a payment | `content/features/checkout/session.mdx`, `api/endpoints/checkouts.md` |
| Next.js | `content/guides/nextjs.mdx`, `content/integrate/sdk/adapters/nextjs.mdx` |
| What somebody bought | `api/endpoints/orders.md`, `api/endpoints/subscriptions.md`, `content/integrate/customer-state.mdx` |
| Check a webhook's signature, retries | `content/integrate/webhooks/delivery.mdx` |
| Which events exist | `content/integrate/webhooks/events.mdx` |
| Refund, dispute | `content/features/refunds.mdx`, `content/features/disputes.mdx` |
| Change, pause, cancel or revoke a subscription | `content/features/subscriptions/manage.mdx` |
| A card that fails | `content/features/subscriptions/failed-payments.mdx` |
| Charge for usage | `content/features/usage-based-billing/` |
| Test without money | `content/integrate/sandbox.mdx` |
| Tokens and scopes | `content/integrate/oat.mdx` |
| Pin an API version | `content/snippets/api-reference/versioning.mdx` |
| Move from Stripe or Lemon Squeezy | `content/migrate.mdx`, `content/migrate-lemon-squeezy.mdx` |
| Fees, countries, what may be sold | `content/merchant-of-record/` |

## Version notes
- Send the version in the `Polar-Version` header. Without it, requests use the current version, which changes every quarter.
- `2027-01` becomes current on January 11, 2027, and `2026-10` becomes deprecated. `content/release-notes/api.mdx` lists what to change first.
- `2026-10` took away the `secret` parameter when creating or updating a webhook endpoint: Polar generates the secret.
- The SDK and cURL examples use `2026-10`, but the MCP server and some CLI commands call `2027-01`. So a command in a guide
  may do something that the `2026-10` API can't, such as granting a benefit by hand or `auto` proration.

## Search tips
"external_customer_id" is your own user's id. "Revoke" ends a subscription at once, "cancel" ends it at the end of the period.
"OAT" is an organization access token. The sandbox has its own API address, `https://sandbox-api.polar.sh`, and its own tokens.
