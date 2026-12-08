# Twilio - Messaging 1.0.0 — MessagingV1DomainConfigMessagingService

## GET /v1/LinkShortening/MessagingService/{MessagingServiceSid}/DomainConfig

operationId: `FetchDomainConfigMessagingService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | Unique string used to identify the Messaging service that this domain should be associated with. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.domain_config_messaging_service` |
