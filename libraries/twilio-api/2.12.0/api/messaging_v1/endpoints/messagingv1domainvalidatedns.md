# Twilio - Messaging 1.0.0 — MessagingV1DomainValidateDns

## GET /v1/LinkShortening/Domains/{DomainSid}/ValidateDns

operationId: `FetchDomainDnsValidation`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DomainSid` | path | string | yes | Unique string used to identify the domain. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.domain_dns_validation` |
