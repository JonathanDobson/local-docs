# Twilio - Trusthub 1.0.0 — TrusthubV1CustomerProfiles

## GET /v1/CustomerProfiles

operationId: `ListCustomerProfile`

Retrieve a list of all Customer-Profiles for an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Status` | query | `customer_profile_enum_status` |  | The verification status of the Customer-Profile resource. |
| `FriendlyName` | query | string |  | The string that you assigned to describe the resource. |
| `PolicySid` | query | string |  | The unique string of a policy that is associated to the Customer-Profile resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v1/CustomerProfiles

operationId: `CreateCustomerProfile`

Create a new Customer-Profile.

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | The string that you assigned to describe the resource. |
| `Email` | string | yes | The email address that will receive updates when the Customer-Profile resource changes status. |
| `PolicySid` | string | yes | The unique string of a policy that is associated to the Customer-Profile resource. |
| `StatusCallback` | string (uri) |  | The URL we call to inform your application of status changes. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `trusthub.v1.customer_profile` |

## GET /v1/CustomerProfiles/{Sid}

operationId: `FetchCustomerProfile`

Fetch a specific Customer-Profile instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Customer-Profile resource. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.customer_profile` |

## POST /v1/CustomerProfiles/{Sid}

operationId: `UpdateCustomerProfile`

Updates a Customer-Profile in an account.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Customer-Profile resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Status` | `customer_profile_enum_status` |  |  |
| `StatusCallback` | string (uri) |  | The URL we call to inform your application of status changes. |
| `FriendlyName` | string |  | The string that you assigned to describe the resource. |
| `Email` | string |  | The email address that will receive updates when the Customer-Profile resource changes status. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `trusthub.v1.customer_profile` |

## DELETE /v1/CustomerProfiles/{Sid}

operationId: `DeleteCustomerProfile`

Delete a specific Customer-Profile.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The unique string that we created to identify the Customer-Profile resource. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
