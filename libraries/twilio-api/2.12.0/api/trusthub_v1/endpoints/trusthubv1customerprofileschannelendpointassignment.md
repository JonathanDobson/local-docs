# Twilio - Trusthub 1.0.0 — TrusthubV1CustomerProfilesChannelEndpointAssignment

## GET /v1/CustomerProfiles/{CustomerProfileSid}/ChannelEndpointAssignments

operationId: `ListCustomerProfileChannelEndpointAssignment`

Retrieve a list of all Assigned Items for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CustomerProfileSid` | path | string | yes | The unique string that we created to identify the CustomerProfile resource. |
| `ChannelEndpointSid` | query | string |  | The SID of an channel endpoint |
| `ChannelEndpointSids` | query | string |  | comma separated list of channel endpoint sids |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/CustomerProfiles/{CustomerProfileSid}/ChannelEndpointAssignments

operationId: `CreateCustomerProfileChannelEndpointAssignment`

Create a new Assigned Item.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CustomerProfileSid` | path | string | yes | The unique string that we created to identify the CustomerProfile resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ChannelEndpointType` | string | yes | The type of channel endpoint. eg: phone-number |
| `ChannelEndpointSid` | string | yes | The SID of an channel endpoint |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.customer_profile.customer_profile_channel_endpoint_assignment` |

## GET /v1/CustomerProfiles/{CustomerProfileSid}/ChannelEndpointAssignments/{Sid}

operationId: `FetchCustomerProfileChannelEndpointAssignment`

Fetch specific Assigned Item Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CustomerProfileSid` | path | string | yes | The unique string that we created to identify the CustomerProfile resource. |
| `Sid` | path | string | yes | The unique string that we created to identify the resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.customer_profile.customer_profile_channel_endpoint_assignment` |

## DELETE /v1/CustomerProfiles/{CustomerProfileSid}/ChannelEndpointAssignments/{Sid}

operationId: `DeleteCustomerProfileChannelEndpointAssignment`

Remove an Assignment Item Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CustomerProfileSid` | path | string | yes | The unique string that we created to identify the CustomerProfile resource. |
| `Sid` | path | string | yes | The unique string that we created to identify the resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
| 409 | Conflict - A Branded Calling trust product still depends on the phone number this assignment holds (error code 60736). Remove the phone number from the Branded Calling trust product first. Match on the code, the message wording may change. The message names the phone number and the blocking Branded Calling bundle. | object |
