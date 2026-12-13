# Twilio - Messaging 1.0.0 — MessagingV1LinkshorteningMessagingService

## POST /v1/LinkShortening/Domains/{DomainSid}/MessagingServices/{MessagingServiceSid}

operationId: `CreateLinkshorteningMessagingService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DomainSid` | path | string | yes | The domain SID to associate with a messaging service. With URL shortening enabled, links in messages sent with the associated messaging service will be shortened to the provided domain |
| `MessagingServiceSid` | path | string | yes | A messaging service SID to associate with a domain. With URL shortening enabled, links in messages sent with the provided messaging service will be shortened to the associated domain |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.linkshortening_messaging_service` |

## DELETE /v1/LinkShortening/Domains/{DomainSid}/MessagingServices/{MessagingServiceSid}

operationId: `DeleteLinkshorteningMessagingService`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DomainSid` | path | string | yes | The domain SID to dissociate from a messaging service. With URL shortening enabled, links in messages sent with the associated messaging service will be shortened to the provided domain |
| `MessagingServiceSid` | path | string | yes | A messaging service SID to dissociate from a domain. With URL shortening enabled, links in messages sent with the provided messaging service will be shortened to the associated domain |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
