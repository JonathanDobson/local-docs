# Twilio - Insights 1.0.0 — InsightsV1Annotation

## GET /v1/Voice/{CallSid}/Annotation

operationId: `FetchAnnotation`

Get the Annotation for a specific Call.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CallSid` | path | string | yes | The unique SID identifier of the Call. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `insights.v1.call.annotation` |

## POST /v1/Voice/{CallSid}/Annotation

operationId: `UpdateAnnotation`

Update an Annotation for a specific Call.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `CallSid` | path | string | yes | The unique string that Twilio created to identify this Call resource. It always starts with a CA. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `AnsweredBy` | `annotation_enum_answered_by` |  | Specify which entity answered the call as determined by Answering Machine Detection. Use this to provide feedback on Answering Machine Detection accuracy. Possible enumerated values, one of: `human`, `machine`. `human` indicates the call was answered by a person. `machine` indicates the call was answered by an answering machine. |
| `ConnectivityIssue` | `annotation_enum_connectivity_issue` |  | Specify if the call had any connectivity issues. Possible enumerated values, one of `no_connectivity_issue`, `invalid_number`, `caller_id`, `dropped_call`, or `number_reachability`. |
| `QualityIssues` | string |  | Specify if the call had any subjective quality issues. Possible values, one or more of `no_quality_issue`, `low_volume`, `choppy_robotic`, `echo`, `dtmf`, `latency`, `owa`, `static_noise`. Use comma separated values to indicate multiple quality issues for the same call. |
| `Spam` | boolean |  | A boolean flag to indicate if the call was a spam call. Use this to provide feedback on whether calls placed from your account were marked as spam, or if inbound calls received by your account were unwanted spam. Use `true` if the call was a spam call. |
| `CallScore` | integer |  | Specify the call score. This is of type integer. Use a range of 1-5 to indicate the call experience score, with the following mapping as a reference for rating the call [5: Excellent, 4: Good, 3 : Fair, 2 : Poor, 1: Bad]. |
| `Comment` | string |  | Specify any comments pertaining to the call. `comment` has a maximum character limit of 100. Twilio does not treat this field as PII, so no PII should be included in the `comment`. |
| `Incident` | string |  | Associate this call with an incident or support ticket. The `incident` parameter is of type string with a maximum character limit of 100. Twilio does not treat this field as PII, so no PII should be included in `incident`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `insights.v1.call.annotation` |
