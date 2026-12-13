# Twilio - Trunking 1.0.0 — TrunkingV1Trunk

## GET /v1/Trunks/{Sid}

operationId: `FetchTrunk`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Trunk resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trunking.v1.trunk` |

## POST /v1/Trunks/{Sid}

operationId: `UpdateTrunk`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the OriginationUrl resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `DomainName` | string |  | The unique address you reserve on Twilio to which you route your SIP traffic. Domain names can contain letters, digits, and `-` and must end with `pstn.twilio.com`. See [Termination Settings](https://www.twilio.com/docs/sip-trunking#termination) for more information. |
| `DisasterRecoveryUrl` | string (uri) |  | The URL we should call using the `disaster_recovery_method` if an error occurs while sending SIP traffic towards the configured Origination URL. We retrieve TwiML from the URL and execute the instructions like any other normal TwiML call. See [Disaster Recovery](https://www.twilio.com/docs/sip-trunking#disaster-recovery) for more information. |
| `DisasterRecoveryMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call the `disaster_recovery_url`. Can be: `GET` or `POST`. |
| `TransferMode` | `trunk_enum_transfer_setting` |  |  |
| `Secure` | boolean |  | Whether Secure Trunking is enabled for the trunk. If enabled, all calls going through the trunk will be secure using SRTP for media and TLS for signaling. If disabled, then RTP will be used for media. See [Secure Trunking](https://www.twilio.com/docs/sip-trunking#securetrunking) for more information. |
| `CnamLookupEnabled` | boolean |  | Whether Caller ID Name (CNAM) lookup should be enabled for the trunk. If enabled, all inbound calls to the SIP Trunk from the United States and Canada automatically perform a CNAM Lookup and display Caller ID data on your phone. See [CNAM Lookups](https://www.twilio.com/docs/sip-trunking#CNAM) for more information. |
| `TransferCallerId` | `trunk_enum_transfer_caller_id` |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trunking.v1.trunk` |

## DELETE /v1/Trunks/{Sid}

operationId: `DeleteTrunk`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Trunk resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Trunks

operationId: `ListTrunk`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Trunks

operationId: `CreateTrunk`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `DomainName` | string |  | The unique address you reserve on Twilio to which you route your SIP traffic. Domain names can contain letters, digits, and `-` and must end with `pstn.twilio.com`. See [Termination Settings](https://www.twilio.com/docs/sip-trunking#termination) for more information. |
| `DisasterRecoveryUrl` | string (uri) |  | The URL we should call using the `disaster_recovery_method` if an error occurs while sending SIP traffic towards the configured Origination URL. We retrieve TwiML from the URL and execute the instructions like any other normal TwiML call. See [Disaster Recovery](https://www.twilio.com/docs/sip-trunking#disaster-recovery) for more information. |
| `DisasterRecoveryMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call the `disaster_recovery_url`. Can be: `GET` or `POST`. |
| `TransferMode` | `trunk_enum_transfer_setting` |  |  |
| `Secure` | boolean |  | Whether Secure Trunking is enabled for the trunk. If enabled, all calls going through the trunk will be secure using SRTP for media and TLS for signaling. If disabled, then RTP will be used for media. See [Secure Trunking](https://www.twilio.com/docs/sip-trunking#securetrunking) for more information. |
| `CnamLookupEnabled` | boolean |  | Whether Caller ID Name (CNAM) lookup should be enabled for the trunk. If enabled, all inbound calls to the SIP Trunk from the United States and Canada automatically perform a CNAM Lookup and display Caller ID data on your phone. See [CNAM Lookups](https://www.twilio.com/docs/sip-trunking#CNAM) for more information. |
| `TransferCallerId` | `trunk_enum_transfer_caller_id` |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trunking.v1.trunk` |
