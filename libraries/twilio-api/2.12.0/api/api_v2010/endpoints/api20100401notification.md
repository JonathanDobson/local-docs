# Twilio - Api 1.0.0 — Api20100401Notification

## GET /2010-04-01/Accounts/{AccountSid}/Notifications/{Sid}.json

operationId: `FetchNotification`

Fetch a notification belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Notification resource to fetch. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Notification resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.notification-instance` |

## GET /2010-04-01/Accounts/{AccountSid}/Notifications.json

operationId: `ListNotification`

Retrieve a list of notifications belonging to the account used to make the request

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Notification resources to read. |
| `Log` | query | integer |  | Only read notifications of the specified log level. Can be: `0` to read only ERROR notifications or `1` to read only WARNING notifications. By default, all notifications are read. |
| `MessageDate` | query | string (date) |  | Only show notifications for the specified date, formatted as `YYYY-MM-DD`. You can also specify an inequality, such as `<=YYYY-MM-DD` for messages logged at or before midnight on a date, or `>=YYYY-MM-DD` for messages logged at or after midnight on a date. |
| `MessageDate<` | query | string (date) |  | Only show notifications for the specified date, formatted as `YYYY-MM-DD`. You can also specify an inequality, such as `<=YYYY-MM-DD` for messages logged at or before midnight on a date, or `>=YYYY-MM-DD` for messages logged at or after midnight on a date. |
| `MessageDate>` | query | string (date) |  | Only show notifications for the specified date, formatted as `YYYY-MM-DD`. You can also specify an inequality, such as `<=YYYY-MM-DD` for messages logged at or before midnight on a date, or `>=YYYY-MM-DD` for messages logged at or after midnight on a date. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
