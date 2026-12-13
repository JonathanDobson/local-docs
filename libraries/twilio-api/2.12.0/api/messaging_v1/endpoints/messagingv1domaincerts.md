# Twilio - Messaging 1.0.0 — MessagingV1DomainCerts

## GET /v1/LinkShortening/Domains/{DomainSid}/Certificate

operationId: `FetchDomainCertV4`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DomainSid` | path | string | yes | Unique string used to identify the domain that this certificate should be associated with. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.domain_cert_v4` |

## POST /v1/LinkShortening/Domains/{DomainSid}/Certificate

operationId: `UpdateDomainCertV4`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DomainSid` | path | string | yes | Unique string used to identify the domain that this certificate should be associated with. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `TlsCert` | string | yes | Contains the full TLS certificate and private for this domain in PEM format: https://en.wikipedia.org/wiki/Privacy-Enhanced_Mail. Twilio uses this information to process HTTPS traffic sent to your domain. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.domain_cert_v4` |
| 201 | Created | `messaging.v1.domain_cert_v4` |

## DELETE /v1/LinkShortening/Domains/{DomainSid}/Certificate

operationId: `DeleteDomainCertV4`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DomainSid` | path | string | yes | Unique string used to identify the domain that this certificate should be associated with. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
