# Twilio - Insights 1.0.0 — InsightsV1Conference

## GET /v1/Conferences/{ConferenceSid}

operationId: `FetchConference`

Get a specific Conference Summary.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConferenceSid` | path | string | yes | The unique SID identifier of the Conference. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `insights.v1.conference` |

## GET /v1/Conferences

operationId: `ListConference`

Get a list of Conference Summaries.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ConferenceSid` | query | string |  | The SID of the conference. |
| `FriendlyName` | query | string |  | Custom label for the conference resource, up to 64 characters. |
| `Status` | query | string |  | Conference status. |
| `CreatedAfter` | query | string |  | Conferences created after the provided timestamp specified in ISO 8601 format |
| `CreatedBefore` | query | string |  | Conferences created before the provided timestamp specified in ISO 8601 format. |
| `MixerRegion` | query | string |  | Twilio region where the conference media was mixed. |
| `Tags` | query | string |  | Tags applied by Twilio for common potential configuration, quality, or performance issues. |
| `Subaccount` | query | string |  | Account SID for the subaccount whose resources you wish to retrieve. |
| `DetectedIssues` | query | string |  | Potential configuration, behavior, or performance issues detected during the conference. |
| `EndReason` | query | string |  | Conference end reason; e.g. last participant left, modified by API, etc. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
