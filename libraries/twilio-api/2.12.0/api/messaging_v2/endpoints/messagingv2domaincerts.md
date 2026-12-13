# Twilio - Messaging 1.0.0 — MessagingV2DomainCerts

## GET /v2/LinkShortening/Domains/{DomainSid}/Certificate

operationId: `FetchDomainCertV4`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DomainSid` | path | string | yes | Unique string used to identify the domain that this certificate should be associated with. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v2.domain_cert_v4` |
