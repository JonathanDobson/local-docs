# Twilio - Numbers 1.0.0 — NumbersV1PortingPortability

## GET /v1/Porting/Portability/PhoneNumber/{PhoneNumber}

operationId: `FetchPortingPortability`

Check if a single phone number can be ported to Twilio

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PhoneNumber` | path | string (phone-number) | yes | Phone number to check portability in e164 format. |
| `TargetAccountSid` | query | string |  | Account Sid to which the number will be ported. This can be used to determine if a sub account already has the number in its inventory or a different sub account. If this is not provided, the authenticated account will be assumed to be the target account. |
| `AddressSid` | query | string |  | Address Sid of customer to which the number will be ported. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v1.porting_portability` |
