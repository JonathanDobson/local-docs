# Twilio - Api 1.0.0 — Api20100401AvailablePhoneNumberCountry

## GET /2010-04-01/Accounts/{AccountSid}/AvailablePhoneNumbers.json

operationId: `ListAvailablePhoneNumberCountry`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) requesting the available phone number Country resources. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /2010-04-01/Accounts/{AccountSid}/AvailablePhoneNumbers/{CountryCode}.json

operationId: `FetchAvailablePhoneNumberCountry`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | path | string | yes | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) requesting the available phone number Country resource. |
| `CountryCode` | path | string (iso-country-code) | yes | The [ISO-3166-1](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) country code of the country to fetch available phone number information about. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `api.v2010.account.available_phone_number_country` |
