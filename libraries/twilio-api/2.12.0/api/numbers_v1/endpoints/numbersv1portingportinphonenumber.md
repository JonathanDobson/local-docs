# Twilio - Numbers 1.0.0 — NumbersV1PortingPortInPhoneNumber

## GET /v1/Porting/PortIn/{PortInRequestSid}/PhoneNumber/{PhoneNumberSid}

operationId: `FetchPortingPortInPhoneNumber`

Fetch a phone number by port in request SID and phone number SID

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PortInRequestSid` | path | string | yes | The SID of the Port In request. This is a unique identifier of the port in request. |
| `PhoneNumberSid` | path | string | yes | The SID of the Phone number. This is a unique identifier of the phone number. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v1.porting_port_in_phone_number` |

## DELETE /v1/Porting/PortIn/{PortInRequestSid}/PhoneNumber/{PhoneNumberSid}

operationId: `DeletePortingPortInPhoneNumber`

Allows to cancel a port in request phone number by SID

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PortInRequestSid` | path | string | yes | The SID of the Port In request. This is a unique identifier of the port in request. |
| `PhoneNumberSid` | path | string | yes | The SID of the Port In request phone number. This is a unique identifier of the phone number. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
