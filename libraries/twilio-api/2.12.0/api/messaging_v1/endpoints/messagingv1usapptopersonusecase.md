# Twilio - Messaging 1.0.0 — MessagingV1UsAppToPersonUsecase

## GET /v1/Services/{MessagingServiceSid}/Compliance/Usa2p/Usecases

operationId: `FetchUsAppToPersonUsecase`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) to fetch the resource from. |
| `BrandRegistrationSid` | query | string |  | The unique string to identify the A2P brand. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.service.us_app_to_person_usecase` |
