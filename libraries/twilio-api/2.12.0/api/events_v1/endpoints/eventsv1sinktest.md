# Twilio - Events 1.0.0 — EventsV1SinkTest

## POST /v1/Sinks/{Sid}/Test

operationId: `CreateSinkTest`

Create a new Sink Test Event for the given Sink.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies the Sink to be Tested. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `events.v1.sink.sink_test` |
| 200 | OK | `events.v1.sink.sink_test` |
