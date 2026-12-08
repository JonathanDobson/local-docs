# Twilio - Sync 1.0.0 — SyncV1StreamMessage

## POST /v1/Services/{ServiceSid}/Streams/{StreamSid}/Messages

operationId: `CreateStreamMessage`

Create a new Stream Message.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Sync Service](https://www.twilio.com/docs/sync/api/service) to create the new Stream Message in. |
| `StreamSid` | path | string | yes | The SID of the Sync Stream to create the new Stream Message resource for. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Data` | object | yes | A JSON string that represents an arbitrary, schema-less object that makes up the Stream Message body. Can be up to 4 KiB in length. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `sync.v1.service.sync_stream.stream_message` |
