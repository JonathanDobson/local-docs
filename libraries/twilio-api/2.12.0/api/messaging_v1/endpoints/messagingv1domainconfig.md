# Twilio - Messaging 1.0.0 — MessagingV1DomainConfig

## GET /v1/LinkShortening/Domains/{DomainSid}/Config

operationId: `FetchDomainConfig`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DomainSid` | path | string | yes | Unique string used to identify the domain that this config should be associated with. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.domain_config` |

## POST /v1/LinkShortening/Domains/{DomainSid}/Config

operationId: `UpdateDomainConfig`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DomainSid` | path | string | yes | Unique string used to identify the domain that this config should be associated with. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FallbackUrl` | string (uri) |  | Any requests we receive to this domain that do not match an existing shortened message will be redirected to the fallback url. These will likely be either expired messages, random misdirected traffic, or intentional scraping. |
| `CallbackUrl` | string (uri) |  | URL to receive click events to your webhook whenever the recipients click on the shortened links |
| `ContinueOnFailure` | boolean |  | Boolean field to set customer delivery preference when there is a failure in linkShortening service |
| `DisableHttps` | boolean |  | Customer's choice to send links with/without "https://" attached to shortened url. If true, messages will not be sent with https:// at the beginning of the url. If false, messages will be sent with https:// at the beginning of the url. False is the default behavior if it is not specified. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.domain_config` |
| 201 | Created | `messaging.v1.domain_config` |
