# Twilio - Voice 1.0.0 — VoiceV1Country

## GET /v1/DialingPermissions/Countries/{IsoCode}

operationId: `FetchDialingPermissionsCountry`

Retrieve voice dialing country permissions identified by the given ISO country code

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IsoCode` | path | string (iso-country-code) | yes | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the DialingPermissions Country resource to fetch |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `voice.v1.dialing_permissions.dialing_permissions_country-instance` |

## GET /v1/DialingPermissions/Countries

operationId: `ListDialingPermissionsCountry`

Retrieve all voice dialing country permissions for this account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `IsoCode` | query | string (iso-country-code) |  | Filter to retrieve the country permissions by specifying the [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) |
| `Continent` | query | string |  | Filter to retrieve the country permissions by specifying the continent |
| `CountryCode` | query | string |  | Filter the results by specified [country codes](https://www.itu.int/itudoc/itu-t/ob-lists/icc/e164_763.html) |
| `LowRiskNumbersEnabled` | query | boolean |  | Filter to retrieve the country permissions with dialing to low-risk numbers enabled. Can be: `true` or `false`. |
| `HighRiskSpecialNumbersEnabled` | query | boolean |  | Filter to retrieve the country permissions with dialing to high-risk special service numbers enabled. Can be: `true` or `false` |
| `HighRiskTollfraudNumbersEnabled` | query | boolean |  | Filter to retrieve the country permissions with dialing to high-risk [toll fraud](https://www.twilio.com/blog/how-to-protect-your-account-from-toll-fraud-with-voice-dialing-geo-permissions-html) numbers enabled. Can be: `true` or `false`. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
