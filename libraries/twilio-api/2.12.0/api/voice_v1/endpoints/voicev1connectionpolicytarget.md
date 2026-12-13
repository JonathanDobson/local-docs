# Twilio - Voice 1.0.0 — VoiceV1ConnectionPolicyTarget

## GET /v1/ConnectionPolicies/{ConnectionPolicySid}/Targets

operationId: `ListConnectionPolicyTarget`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConnectionPolicySid` | path | string | yes | The SID of the Connection Policy from which to read the Targets. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/ConnectionPolicies/{ConnectionPolicySid}/Targets

operationId: `CreateConnectionPolicyTarget`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConnectionPolicySid` | path | string | yes | The SID of the Connection Policy that owns the Target. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Target` | string (uri) | yes | The SIP address you want Twilio to route your calls to. This must be a `sip:` schema. `sips` is NOT supported. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It is not unique and can be up to 255 characters long. |
| `Priority` | integer |  | The relative importance of the target. Can be an integer from 0 to 65535, inclusive, and the default is 10. The lowest number represents the most important target. |
| `Weight` | integer |  | The value that determines the relative share of the load the Target should receive compared to other Targets with the same priority. Can be an integer from 1 to 65535, inclusive, and the default is 10. Targets with higher values receive more load than those with lower ones with the same priority. |
| `Enabled` | boolean |  | Whether the Target is enabled. The default is `true`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `voice.v1.connection_policy.connection_policy_target` |

## GET /v1/ConnectionPolicies/{ConnectionPolicySid}/Targets/{Sid}

operationId: `FetchConnectionPolicyTarget`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConnectionPolicySid` | path | string | yes | The SID of the Connection Policy that owns the Target. |
| `Sid` | path | string | yes | The unique string that we created to identify the Target resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.connection_policy.connection_policy_target` |

## POST /v1/ConnectionPolicies/{ConnectionPolicySid}/Targets/{Sid}

operationId: `UpdateConnectionPolicyTarget`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConnectionPolicySid` | path | string | yes | The SID of the Connection Policy that owns the Target. |
| `Sid` | path | string | yes | The unique string that we created to identify the Target resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It is not unique and can be up to 255 characters long. |
| `Target` | string (uri) |  | The SIP address you want Twilio to route your calls to. This must be a `sip:` schema. `sips` is NOT supported. |
| `Priority` | integer |  | The relative importance of the target. Can be an integer from 0 to 65535, inclusive. The lowest number represents the most important target. |
| `Weight` | integer |  | The value that determines the relative share of the load the Target should receive compared to other Targets with the same priority. Can be an integer from 1 to 65535, inclusive. Targets with higher values receive more load than those with lower ones with the same priority. |
| `Enabled` | boolean |  | Whether the Target is enabled. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.connection_policy.connection_policy_target` |

## DELETE /v1/ConnectionPolicies/{ConnectionPolicySid}/Targets/{Sid}

operationId: `DeleteConnectionPolicyTarget`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConnectionPolicySid` | path | string | yes | The SID of the Connection Policy that owns the Target. |
| `Sid` | path | string | yes | The unique string that we created to identify the Target resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
