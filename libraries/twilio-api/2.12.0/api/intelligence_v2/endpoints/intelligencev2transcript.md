# Twilio - Intelligence 1.0.0 — IntelligenceV2Transcript

## GET /v2/Transcripts

operationId: `ListTranscript`

Retrieve a list of Transcripts for a given service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | query | string |  | The unique SID identifier of the Service. |
| `BeforeStartTime` | query | string |  | Filter by before StartTime. |
| `AfterStartTime` | query | string |  | Filter by after StartTime. |
| `BeforeDateCreated` | query | string |  | Filter by before DateCreated. |
| `AfterDateCreated` | query | string |  | Filter by after DateCreated. |
| `Status` | query | string |  | Filter by status. |
| `LanguageCode` | query | string |  | Filter by Language Code. |
| `SourceSid` | query | string |  | Filter by SourceSid. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Transcripts

operationId: `CreateTranscript`

Create a new Transcript for the service

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `ServiceSid` | string | yes | The unique SID identifier of the Service. |
| `Channel` | object | yes | JSON object describing Media Channel including Source and Participants |
| `CustomerKey` | string |  | Used to store client provided metadata. Maximum of 64 double-byte UTF8 characters. |
| `MediaStartTime` | string (date-time) |  | The date that this Transcript's media was started, given in ISO 8601 format. |

| Response | Description | Body |
|---|---|---|
| 202 | Accepted | `intelligence.v2.transcript` |

## GET /v2/Transcripts/{Sid}

operationId: `FetchTranscript`

Fetch a specific Transcript.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Transcript. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `intelligence.v2.transcript` |

## DELETE /v2/Transcripts/{Sid}

operationId: `DeleteTranscript`

Delete a specific Transcript.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Transcript. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
