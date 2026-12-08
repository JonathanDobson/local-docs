# Twilio - Voice 1.0.0 — VoiceV1ArchivedCall

## DELETE /v1/Archives/{Date}/Calls/{Sid}

operationId: `DeleteArchivedCall`

Delete an archived call record from Bulk Export. Note: this does not also delete the record from the Voice API.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Date` | path | string (date) | yes | The date of the Call in UTC. |
| `Sid` | path | string | yes | The Twilio-provided Call SID that uniquely identifies the Call resource to delete |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
