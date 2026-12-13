# Twilio - Api 1.0.0 — Api20100401UserDefinedMessageSubscription

## POST /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/UserDefinedMessageSubscriptions.json

operationId: `CreateUserDefinedMessageSubscription`

Subscribe to User Defined Messages for a given Call SID.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that subscribed to the User Defined Messages. |
| `CallSid` | path | string | yes | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the User Defined Messages subscription is associated with. This refers to the Call SID that is producing the user defined messages. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Callback` | string (uri) | yes | The URL we should call using the `method` to send user defined events to your application. URLs must contain a valid hostname (underscores are not permitted). |
| `IdempotencyKey` | string |  | A unique string value to identify API call. This should be a unique string value per API call and can be a randomly generated. |
| `Method` | string (http-method) enum: GET, POST |  | The HTTP method Twilio will use when requesting the above `Url`. Either `GET` or `POST`. Default is `POST`. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `api.v2010.account.call.user_defined_message_subscription` |

## DELETE /2010-04-01/Accounts/{AccountSid}/Calls/{CallSid}/UserDefinedMessageSubscriptions/{Sid}.json

operationId: `DeleteUserDefinedMessageSubscription`

Delete a specific User Defined Message Subscription.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that subscribed to the User Defined Messages. |
| `CallSid` | path | string | yes | The SID of the [Call](https://www.twilio.com/docs/voice/api/call-resource) the User Defined Message Subscription is associated with. This refers to the Call SID that is producing the User Defined Messages. |
| `Sid` | path | string | yes | The SID that uniquely identifies this User Defined Message Subscription. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
