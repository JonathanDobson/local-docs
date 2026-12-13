# Twilio - Messaging 1.0.0 — MessagingV1UsAppToPerson

## GET /v1/Services/{MessagingServiceSid}/Compliance/Usa2p

operationId: `ListUsAppToPerson`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) to fetch the resource from. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |
| `X-Twilio-Api-Version` | header | string |  | The version of the Messaging API to use for this request |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Services/{MessagingServiceSid}/Compliance/Usa2p

operationId: `CreateUsAppToPerson`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) to create the resources from. |
| `X-Twilio-Api-Version` | header | string |  | The version of the Messaging API to use for this request |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `BrandRegistrationSid` | string | yes | A2P Brand Registration SID |
| `Description` | string | yes | A short description of what this SMS campaign does. Min length: 40 characters. Max length: 4096 characters. |
| `MessageFlow` | string | yes | Required for all Campaigns. Details around how a consumer opts-in to their campaign, therefore giving consent to receive their messages. If multiple opt-in methods can be used for the same campaign, they must all be listed. 40 character minimum. 2048 character maximum. |
| `MessageSamples` | array of string | yes | An array of sample message strings, min two and max five. Min length for each sample: 20 chars. Max length for each sample: 1024 chars. |
| `UsAppToPersonUsecase` | string | yes | A2P Campaign Use Case. Examples: [ 2FA, EMERGENCY, MARKETING..] |
| `HasEmbeddedLinks` | boolean | yes | Indicates that this SMS campaign will send messages that contain links. |
| `HasEmbeddedPhone` | boolean | yes | Indicates that this SMS campaign will send messages that contain phone numbers. |
| `OptInMessage` | string |  | If end users can text in a keyword to start receiving messages from this campaign, the auto-reply messages sent to the end users must be provided. The opt-in response should include the Brand name, confirmation of opt-in enrollment to a recurring message campaign, how to get help, and clear description of how to opt-out. This field is required if end users can text in a keyword to start receiving messages from this campaign. 20 character minimum. 320 character maximum. |
| `OptOutMessage` | string |  | Upon receiving the opt-out keywords from the end users, Twilio customers are expected to send back an auto-generated response, which must provide acknowledgment of the opt-out request and confirmation that no further messages will be sent. It is also recommended that these opt-out messages include the brand name. This field is required if managing opt out keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). 20 character minimum. 320 character maximum. |
| `HelpMessage` | string |  | When customers receive the help keywords from their end users, Twilio customers are expected to send back an auto-generated response; this may include the brand name and additional support contact information. This field is required if managing help keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). 20 character minimum. 320 character maximum. |
| `OptInKeywords` | array of string |  | If end users can text in a keyword to start receiving messages from this campaign, those keywords must be provided. This field is required if end users can text in a keyword to start receiving messages from this campaign. Values must be alphanumeric. 255 character maximum. |
| `OptOutKeywords` | array of string |  | End users should be able to text in a keyword to stop receiving messages from this campaign. Those keywords must be provided. This field is required if managing opt out keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). Values must be alphanumeric. 255 character maximum. |
| `HelpKeywords` | array of string |  | End users should be able to text in a keyword to receive help. Those keywords must be provided as part of the campaign registration request. This field is required if managing help keywords yourself (i.e. not using Twilio's Default or Advanced Opt Out features). Values must be alphanumeric. 255 character maximum. |
| `SubscriberOptIn` | boolean |  | A boolean that specifies whether campaign has Subscriber Optin or not. |
| `AgeGated` | boolean |  | A boolean that specifies whether campaign is age gated or not. |
| `DirectLending` | boolean |  | A boolean that specifies whether campaign allows direct lending or not. |
| `PrivacyPolicyUrl` | string (uri) |  | The URL of the privacy policy for the campaign. |
| `TermsAndConditionsUrl` | string (uri) |  | The URL of the terms and conditions for the campaign. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `messaging.v1.service.us_app_to_person_response` |

## GET /v1/Services/{MessagingServiceSid}/Compliance/Usa2p/{Sid}

operationId: `FetchUsAppToPerson`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) to fetch the resource from. |
| `Sid` | path | string | yes | The SID of the US A2P Compliance resource to fetch `QE2c6890da8086d771620e9b13fadeba0b`. |
| `X-Twilio-Api-Version` | header | string |  | The version of the Messaging API to use for this request |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.service.us_app_to_person_response` |

## POST /v1/Services/{MessagingServiceSid}/Compliance/Usa2p/{Sid}

operationId: `UpdateUsAppToPerson`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/services/api) to update the resource from. |
| `Sid` | path | string | yes | The SID of the US A2P Compliance resource to update `QE2c6890da8086d771620e9b13fadeba0b`. |
| `X-Twilio-Api-Version` | header | string |  | The version of the Messaging API to use for this request |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `HasEmbeddedLinks` | boolean | yes | Indicates that this SMS campaign will send messages that contain links. |
| `HasEmbeddedPhone` | boolean | yes | Indicates that this SMS campaign will send messages that contain phone numbers. |
| `MessageSamples` | array of string | yes | An array of sample message strings, min two and max five. Min length for each sample: 20 chars. Max length for each sample: 1024 chars. |
| `MessageFlow` | string | yes | Required for all Campaigns. Details around how a consumer opts-in to their campaign, therefore giving consent to receive their messages. If multiple opt-in methods can be used for the same campaign, they must all be listed. 40 character minimum. 2048 character maximum. |
| `Description` | string | yes | A short description of what this SMS campaign does. Min length: 40 characters. Max length: 4096 characters. |
| `AgeGated` | boolean | yes | A boolean that specifies whether campaign requires age gate for federally legal content. |
| `DirectLending` | boolean | yes | A boolean that specifies whether campaign allows direct lending or not. |
| `PrivacyPolicyUrl` | string (uri) |  | The URL of the privacy policy for the campaign. |
| `TermsAndConditionsUrl` | string (uri) |  | The URL of the terms and conditions for the campaign. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `messaging.v1.service.us_app_to_person_response` |

## DELETE /v1/Services/{MessagingServiceSid}/Compliance/Usa2p/{Sid}

operationId: `DeleteUsAppToPerson`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `MessagingServiceSid` | path | string | yes | The SID of the [Messaging Service](https://www.twilio.com/docs/messaging/api/service-resource) to delete the resource from. |
| `Sid` | path | string | yes | The SID of the US A2P Compliance resource to delete `QE2c6890da8086d771620e9b13fadeba0b`. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
