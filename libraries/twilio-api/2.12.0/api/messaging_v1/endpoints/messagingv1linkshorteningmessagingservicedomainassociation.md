# Twilio - Messaging 1.0.0 — MessagingV1LinkshorteningMessagingServiceDomainAssociation

## GET /v1/LinkShortening/MessagingServices/{MessagingServiceSid}/Domain

operationId: `FetchLinkshorteningMessagingServiceDomainAssociation`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | Unique string used to identify the Messaging service that this domain should be associated with. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.linkshortening_messaging_service_domain_association` |
