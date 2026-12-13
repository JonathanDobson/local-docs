# Twilio - Lookups 1.0.0 — LookupsV1PhoneNumber

## GET /v1/PhoneNumbers/{PhoneNumber}

operationId: `FetchPhoneNumber`

Fetch information about a phone number

Fetch information about a phone number. You can use this endpoint to retrieve the carrier and caller name for a phone number, as well as any installed Add-ons.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PhoneNumber` | path | string | yes | The phone number to lookup in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `CountryCode` | query | string |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) of the phone number to fetch. This is used to specify the country when the phone number is provided in a national format. |
| `Type` | query | array of string |  | The type of information to return. Can be: `carrier` or `caller-name`. The default is null. To retrieve both types of information, specify this parameter twice; once with `carrier` and once with `caller-name` as the value. |
| `AddOns` | query | array of string |  | The `unique_name` of an Add-on you would like to invoke. Can be the `unique_name` of an Add-on that is installed on your account. You can specify multiple instances of this parameter to invoke multiple Add-ons. For more information about Add-ons, see the [Add-ons documentation](https://www.twilio.com/docs/add-ons). |
| `AddOnsData` | query | object (prefixed-collapsible-map-AddOns) |  | Data specific to the add-on you would like to invoke. The content and format of this value depends on the add-on. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `lookups.v1.phone_number` |
