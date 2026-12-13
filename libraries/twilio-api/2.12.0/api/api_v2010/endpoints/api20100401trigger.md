# Twilio - Api 1.0.0 — Api20100401Trigger

## GET /2010-04-01/Accounts/{AccountSid}/Usage/Triggers/{Sid}.json

operationId: `FetchUsageTrigger`

Fetch and instance of a usage-trigger

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the UsageTrigger resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the UsageTrigger resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.usage.usage_trigger` |

## POST /2010-04-01/Accounts/{AccountSid}/Usage/Triggers/{Sid}.json

operationId: `UpdateUsageTrigger`

Update an instance of a usage trigger

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the UsageTrigger resources to update. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the UsageTrigger resource to update. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `callback_url`. Can be: `GET` or `POST` and the default is `POST`. |
| `CallbackUrl` | string (uri) |  | The URL we should call using `callback_method` when the trigger fires. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.usage.usage_trigger` |

## DELETE /2010-04-01/Accounts/{AccountSid}/Usage/Triggers/{Sid}.json

operationId: `DeleteUsageTrigger`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the UsageTrigger resources to delete. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the UsageTrigger resource to delete. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /2010-04-01/Accounts/{AccountSid}/Usage/Triggers.json

operationId: `ListUsageTrigger`

Retrieve a list of usage-triggers belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the UsageTrigger resources to read. |
| `Recurring` | query | `usage_trigger_enum_recurring` |  | The frequency of recurring UsageTriggers to read. Can be: `daily`, `monthly`, or `yearly` to read recurring UsageTriggers. An empty value or a value of `alltime` reads non-recurring UsageTriggers. |
| `TriggerBy` | query | `usage_trigger_enum_trigger_field` |  | The trigger field of the UsageTriggers to read. Can be: `count`, `usage`, or `price` as described in the [UsageRecords documentation](https://www.twilio.com/docs/usage/api/usage-record#usage-count-price). |
| `UsageCategory` | query | string |  | The usage category of the UsageTriggers to read. Must be a supported [usage categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories). |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /2010-04-01/Accounts/{AccountSid}/Usage/Triggers.json

operationId: `CreateUsageTrigger`

Create a new UsageTrigger

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that will create the resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `CallbackUrl` | string (uri) | yes | The URL we should call using `callback_method` when the trigger fires. |
| `TriggerValue` | string | yes | The usage value at which the trigger should fire. For convenience, you can use an offset value such as `+30` to specify a trigger_value that is 30 units more than the current usage value. Be sure to urlencode a `+` as `%2B`. |
| `UsageCategory` | string | yes | The usage category that the trigger should watch. Use one of the supported [usage categories](https://www.twilio.com/docs/usage/api/usage-record#usage-categories) for this value. |
| `CallbackMethod` | string (http-method) enum: GET, POST |  | The HTTP method we should use to call `callback_url`. Can be: `GET` or `POST` and the default is `POST`. |
| `FriendlyName` | string |  | A descriptive string that you create to describe the resource. It can be up to 64 characters long. |
| `Recurring` | `usage_trigger_enum_recurring` |  |  |
| `TriggerBy` | `usage_trigger_enum_trigger_field` |  |  |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.usage.usage_trigger` |
