# Twilio - Trunking 1.0.0 — TrunkingV1CredentialList

## GET /v1/Trunks/{TrunkSid}/CredentialLists/{Sid}

operationId: `FetchCredentialList`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to fetch the credential list. |
| `Sid` | path | string | yes | The unique string that we created to identify the CredentialList resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trunking.v1.trunk.credential_list` |

## DELETE /v1/Trunks/{TrunkSid}/CredentialLists/{Sid}

operationId: `DeleteCredentialList`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to delete the credential list. |
| `Sid` | path | string | yes | The unique string that we created to identify the CredentialList resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Trunks/{TrunkSid}/CredentialLists

operationId: `ListCredentialList`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk from which to read the credential lists. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/Trunks/{TrunkSid}/CredentialLists

operationId: `CreateCredentialList`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `TrunkSid` | path | string | yes | The SID of the Trunk to associate the credential list with. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CredentialListSid` | string | yes | The SID of the [Credential List](https://www.twilio.com/docs/voice/sip/api/sip-credentiallist-resource) that you want to associate with the trunk. Once associated, we will authenticate access to the trunk against this list. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trunking.v1.trunk.credential_list` |
