# Twilio - Numbers 1.0.0 — NumbersV1PortingPortIn

## POST /v1/Porting/PortIn

operationId: `CreatePortingPortIn`

Allows to create a new port in request

Request body (application/json): `numbers.v1.porting_port_in_create`

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `numbers.v1.porting_port_in` |

## GET /v1/Porting/PortIn/{PortInRequestSid}

operationId: `FetchPortingPortIn`

Fetch a port in request by SID

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PortInRequestSid` | path | string | yes | The SID of the Port In request. This is a unique identifier of the port in request. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `numbers.v1.porting_port_in` |

## DELETE /v1/Porting/PortIn/{PortInRequestSid}

operationId: `DeletePortingPortIn`

Allows to cancel a port in request by SID

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PortInRequestSid` | path | string | yes | The SID of the Port In request. This is a unique identifier of the port in request. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |

## GET /v1/Porting/PortIn/PortInRequests

operationId: `ListPortInRequests`

Fetch all PortInRequests for a user

Retrieve a list of all PortInRequests for a user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Token` | query | string |  | Page start token, if null then it will start from the beginning |
| `Size` | query | integer (int32) |  | Number of items per page |
| `PortInRequestSid` | query | string |  | Filter by Port in request SID, supports multiple values separated by comma |
| `PortInRequestStatus` | query | string |  | Filter by Port In request status |
| `CreatedBefore` | query | string |  | Find all created before a certain date |
| `CreatedAfter` | query | string |  | Find all created after a certain date |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
