# Twilio Node.js helper library (twilio-node) 5.13.1

Twilio's official Node.js SDK, npm package **`twilio`**, version **5.13.1**
(released 2026-03-24, the newest 5.x). That's the version UltraVisit's server installs
(`server/package-lock.json` on DEV; range `^5.11.2`). Taken from
`github.com/twilio/twilio-node` at tag `5.13.1` (commit `462c49d`), MIT licensed. The
library is generated from Twilio's OpenAPI specs, so its TypeScript source is its API
reference: every `.ts` file is here, wrapped verbatim in a Markdown page. The REST
API itself is in **`twilio-api`**; product guides are in the local-only **`twilio-guides`**.

## Layout

| Path | What it holds |
|---|---|
| `content/twilio-node/README.md` | Install, supported Node versions, client setup, env vars, auto-retry, HTTP agent, region/edge, paging, debug logging, error handling, PKCV, custom HTTP client, webhook validation |
| `content/twilio-node/UPGRADE.md`, `VERSIONS.md` | Breaking changes per major (incl. 4.x → 5.x) and the versioning/support policy |
| `content/twilio-node/examples/`, `advanced-examples/` | Sending messages and calls, Express webhook validation (`express.js`), TypeScript, PKCV, OAuth, a custom HTTP client |
| `content/api-reference/src/rest/<product>/<version>/…` | One page per resource: the `…Context`, `…Instance` and `…ListInstance` classes and their option interfaces with per-field docs |
| `content/api-reference/src/webhooks/webhooks.ts.md` | `validateRequest`, `validateRequestWithBody`, `webhook()` Express middleware |
| `content/api-reference/src/twiml/` | `VoiceResponse`, `MessagingResponse`, `FaxResponse` TwiML builders |
| `content/api-reference/src/jwt/` | `AccessToken` (Voice/Video/Chat grants), `ClientCapability`, TaskRouter capability, request validation JWT |
| `content/api-reference/src/base/` | `RequestClient` (HTTP, auto-retry), `RestException`, `Page`, `BaseTwilio` (client options) |
| `content/release-notes/CHANGES.md` | Changelog, newest first, ending at 5.13.1 |

## Where to look for…

| Task | File |
|---|---|
| Create a client (`require('twilio')(accountSid, authToken, opts)`; `TWILIO_ACCOUNT_SID` / `TWILIO_AUTH_TOKEN` env vars) | `twilio-node/README.md` |
| Send an SMS: `client.messages.create({ to, from or messagingServiceSid, body, statusCallback, … })` | `api-reference/src/rest/api/v2010/account/message.ts.md` (`MessageListInstanceCreateOptions`) |
| Calls | `api-reference/src/rest/api/v2010/account/call.ts.md` |
| Verify OTP: `client.verify.v2.services(sid).verifications.create(…)` / `.verificationChecks.create(…)` | `api-reference/src/rest/verify/v2/service/verification.ts.md`, `verificationCheck.ts.md` |
| Lookup a phone number | `api-reference/src/rest/lookups/v2/phoneNumber.ts.md` |
| Validate incoming webhook signatures (`X-Twilio-Signature`) | `api-reference/src/webhooks/webhooks.ts.md`, `twilio-node/examples/express.js.md` |
| Reply with TwiML | `api-reference/src/twiml/MessagingResponse.ts.md`, `VoiceResponse.ts.md` |
| Retry on HTTP 429 (`autoRetry`, `maxRetries`, default 3) | `twilio-node/README.md`, `api-reference/src/base/RequestClient.ts.md` |
| Errors (`RestException`: `code`, `status`, `moreInfo`) | `twilio-node/README.md` ("Handle exceptions"), `api-reference/src/base/RestException.ts.md` |
| Paging (`list`, `each`, `page`; `limit`, `pageSize`) | `twilio-node/README.md` ("Iterate through records") |
| Region and edge (`region: 'au1', edge: 'sydney'`) | `twilio-node/README.md` |
| Access tokens for Voice/Video clients | `api-reference/src/jwt/AccessToken.ts.md` |
| What changed in a release | `release-notes/CHANGES.md` |

## Version notes

- 5.0.0 (2024-03-12): the library became auto-generated from OpenAPI and added JSON
  request bodies; UPGRADE.md says 4.x → 5.x has no breaking changes to existing APIs.
- README lists Node.js 14, 16, 18, 20 and 22 (LTS) as supported, TypeScript 2.9+.
  Don't use it in front-end code: it would expose your credentials.
- 5.13.1 is the last 5.x; 6.x began 2026-04-20 (6.4.0 current). Read the 6.x upgrade
  notes before moving; they aren't in this set.
- `twilio-api` (twilio-oai 2.12.0, December 2026) describes a newer API than this SDK
  wraps, so a field there may have no option here.

## Search tips

- Options interfaces are named `<Resource><ListInstance|Context><Create|Update|…>Options`
  (e.g. `MessageListInstanceCreateOptions`); option names are camelCase (`statusCallback`)
  where the REST API uses PascalCase (`StatusCallback`).
- Resource paths mirror the REST API: `src/rest/<product>/<version>/…`
  (`api/v2010/account/message.ts.md` is `/2010-04-01/Accounts/{AccountSid}/Messages`).
- Shortcuts like `client.messages` map to `client.api.v2010.account.messages`.
