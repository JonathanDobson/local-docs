# Twilio - Messaging 1.0.0 — MessagingV1RequestManagedCert

## POST /v1/LinkShortening/Domains/{DomainSid}/RequestManagedCert

operationId: `UpdateRequestManagedCert`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `DomainSid` | path | string | yes | Unique string used to identify the domain that this certificate should be associated with. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.request_managed_cert` |
| 201 | Created | `messaging.v1.request_managed_cert` |
