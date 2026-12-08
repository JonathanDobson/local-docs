# Twilio REST API reference (twilio-oai 2.12.0)

Twilio's REST API reference, generated from Twilio's official OpenAPI specs in
`github.com/twilio/twilio-oai`, tag **2.12.0** (released 2026-12-03, commit
`67eef84`), MIT licensed. Each Twilio product is its own API on its own host
(`api.twilio.com`, `messaging.twilio.com`, `verify.twilio.com`, …), so there is one
spec and one folder per product and API version. Guides, TwiML, webhook parameters
and error codes are in the separate local-only **`twilio-guides`** set.

## Layout

| Path | What it holds |
|---|---|
| `api/<product>_<version>/endpoints/<resource>.md` | One page per resource: every operation (method, path, operationId, query/path parameters, form-body fields with required flags, responses). |
| `api/<product>_<version>/schemas.md` | Every response object and its fields for that product. |
| `api/spec/twilio_<product>_<version>.json` | The official specs, unchanged: source of truth. Local only (git-ignored: their example SIDs trip GitHub push protection); re-fetch with `tools/git_docs.sh` as the manifest says. |
| `content/release-notes/CHANGES.md` | twilio-oai changelog, newest first (per release, per product). |

Products: `api_v2010` (the core API), `messaging_v1/v2/v3`, `verify_v2`,
`lookups_v1/v2`, `conversations_v1/v2`, `voice_v1/v2/v3`, `video_v1`, `studio_v1/v2`,
`serverless_v1`, `sync_v1`, `trusthub_v1`, `numbers_v1/v2`, `content_v1/v2`,
`events_v1`, `iam_v1`, `iam_organizations`, `accounts_v1`, `taskrouter_v1`,
`flex_v1/v2`, `notify_v1`, `proxy_v1`, `pricing_v1/v2`, `monitor_v1/v2`,
`insights_v1/v2/v3`, `intelligence_v2/v3`, `trunking_v1`, `wireless_v1`,
`supersim_v1`, `chat_*`, `ip_messaging_*`, `preview` and others.

## Where to look for…

| Task | File |
|---|---|
| Send an SMS/MMS/WhatsApp message (`POST /2010-04-01/Accounts/{AccountSid}/Messages.json`: `To`, `From` or `MessagingServiceSid`, `Body`, `MediaUrl`, `ContentSid`, `StatusCallback`, `SendAt`) | `api/api_v2010/endpoints/api20100401message.md` |
| Make or modify a phone call | `api/api_v2010/endpoints/api20100401call.md` |
| Buy / configure phone numbers | `api/api_v2010/endpoints/api20100401incomingphonenumber.md`, `api20100401availablephonenumbercountry.md` |
| Messaging Services, A2P 10DLC brand and campaign registration | `api/messaging_v1/endpoints/` (e.g. `messagingv1brandregistration.md`) |
| Send and check a verification code (OTP) | `api/verify_v2/endpoints/verifyv2verification.md`, `verifyv2verificationcheck.md`, `verifyv2service.md` |
| Look up a phone number (carrier, line type) | `api/lookups_v2/endpoints/lookupsv2phonenumber.md` |
| API keys and auth tokens | `api/iam_v1/endpoints/`, `api/accounts_v1/endpoints/accountsv1secondaryauthtoken.md` |
| Conversations | `api/conversations_v1/endpoints/` |
| Content templates (WhatsApp templates) | `api/content_v1/endpoints/` |
| Event Streams (sinks, subscriptions) | `api/events_v1/endpoints/` |
| Fields of a returned object (e.g. message `status`) | `api/<product>/schemas.md` |
| What changed in a release | `content/release-notes/CHANGES.md` |

## Version notes

- 2.12.0 adds the `CallerDisplayName` parameter to create call and the
  `callerDisplayName` attribute on TwiML `<Dial>`, and makes the SMS Pumping
  Protection API public (`ProtectionMode` values `sms-pumping-protection` and
  `disabled`) — see `CHANGES.md`.
- Twilio's specs are versioned per product (`2010-04-01` for the core API, `v1`,
  `v2`… for newer products); the twilio-oai tag versions the whole bundle.

## Search tips

- Authentication is HTTP Basic with the Account SID and Auth Token (or an API key
  SID and secret): scheme `accountSid_authToken` in every spec; Verify also has
  `access_token_bearer`.
- Request bodies are `application/x-www-form-urlencoded` with PascalCase field
  names (`To`, `From`, `Body`); responses use snake_case (`date_sent`, `error_code`).
- Resource IDs are *SIDs* with a two-letter prefix (`AC…` account, `SM…`/`MM…`
  message, `CA…` call, `PN…` phone number, `MG…` messaging service, `VA…` Verify
  service).
- Search by operationId (`CreateMessage`, `CreateVerification`, `FetchPhoneNumber`).
