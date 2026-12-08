# Twilio - Voice 1.0.0 — VoiceV1HighriskSpecialPrefix

## GET /v1/DialingPermissions/Countries/{IsoCode}/HighRiskSpecialPrefixes

operationId: `ListDialingPermissionsHrsPrefixes`

Fetch the high-risk special services prefixes from the country resource corresponding to the [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IsoCode` | path | string (iso-country-code) | yes | The [ISO 3166-1 country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) to identify the country permissions from which high-risk special service number prefixes are fetched |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
