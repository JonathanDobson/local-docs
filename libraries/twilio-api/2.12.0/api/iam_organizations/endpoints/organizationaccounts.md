# Organization Public API 1.0.0 — OrganizationAccounts

## GET /Organizations/{OrganizationSid}/Accounts

operationId: `ListOrganizationAccounts`

List organization accounts

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |
| `PageSize` | query | integer (int32) |  |  |
| `PageToken` | query | string |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Organization account list | `PublicApiAccountResponsePage` |
| 403 | Unauthorized | object |
| 404 | Account not found | object |

## GET /Organizations/{OrganizationSid}/Accounts/{AccountSid}

operationId: `FetchOrganizationAccount`

Get details of organization account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `OrganizationSid` | path | string (OrganizationSid) | yes |  |
| `AccountSid` | path | string (AccountSid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Get details of organization account | `PublicApiAccountResponse` |
| 403 | Unauthorized | object |
| 404 | Account does not belong to Organization | object |
