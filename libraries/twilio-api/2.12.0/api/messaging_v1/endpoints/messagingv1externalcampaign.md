# Twilio - Messaging 1.0.0 — MessagingV1ExternalCampaign

## POST /v1/Services/PreregisteredUsa2p

operationId: `CreateExternalCampaign`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CampaignId` | string | yes | ID of the preregistered campaign. |
| `MessagingServiceSid` | string | yes | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) that the resource is associated with. |
| `CnpMigration` | boolean |  | Customers should use this flag during the ERC registration process to indicate to Twilio that the campaign being registered is undergoing CNP migration. It is important for the user to first trigger the CNP migration process for said campaign in their CSP portal and have Twilio accept the sharing request, before making this api call. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.external_campaign` |
