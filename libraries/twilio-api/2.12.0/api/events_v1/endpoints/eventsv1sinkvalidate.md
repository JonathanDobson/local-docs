# Twilio - Events 1.0.0 — EventsV1SinkValidate

## POST /v1/Sinks/{Sid}/Validate

operationId: `CreateSinkValidate`

Validate that a test event for a Sink was received.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the Sink being validated. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `TestId` | string | yes | A 34 character string that uniquely identifies the test event for a Sink being validated. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `events.v1.sink.sink_validate` |
