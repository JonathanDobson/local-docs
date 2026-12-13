# Twilio - Trusthub 1.0.0 — TrusthubV1CustomerProfilesEvaluations

## GET /v1/CustomerProfiles/{CustomerProfileSid}/Evaluations

operationId: `ListCustomerProfileEvaluation`

Retrieve a list of Evaluations associated to the customer_profile resource.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CustomerProfileSid` | path | string | yes | The unique string that we created to identify the CustomerProfile resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/CustomerProfiles/{CustomerProfileSid}/Evaluations

operationId: `CreateCustomerProfileEvaluation`

Create a new Evaluation

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CustomerProfileSid` | path | string | yes | The unique string that we created to identify the CustomerProfile resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `PolicySid` | string | yes | The unique string of a policy that is associated to the customer_profile resource. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.customer_profile.customer_profile_evaluation` |

## GET /v1/CustomerProfiles/{CustomerProfileSid}/Evaluations/{Sid}

operationId: `FetchCustomerProfileEvaluation`

Fetch specific Evaluation Instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CustomerProfileSid` | path | string | yes | The unique string that we created to identify the customer_profile resource. |
| `Sid` | path | string | yes | The unique string that identifies the Evaluation resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.customer_profile.customer_profile_evaluation` |
