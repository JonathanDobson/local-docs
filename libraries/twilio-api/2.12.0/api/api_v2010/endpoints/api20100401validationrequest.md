# Twilio - Api 1.0.0 — Api20100401ValidationRequest

## POST /2010-04-01/Accounts/{AccountSid}/OutgoingCallerIds.json

operationId: `CreateValidationRequest`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) responsible for the new caller ID resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PhoneNumber` | string (phone-number) | yes | The phone number to verify in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the new caller ID resource. It can be up to 64 characters long. The default value is a formatted version of the phone number. |
| `CallDelay` | integer |  | The number of seconds to delay before initiating the verification call. Can be an integer between `0` and `60`, inclusive. The default is `0`. |
| `Extension` | string |  | The digits to dial after connecting the verification call. |
| `StatusCallback` | string (uri) |  | The URL we should call using the `status_callback_method` to send status information about the verification process to your application. |
| `StatusCallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `status_callback`. Can be: `GET` or `POST`, and the default is `POST`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.validation_request` |
