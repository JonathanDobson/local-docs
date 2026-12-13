# Twilio - Lookups 1.0.0 — schemas

## LogDetails

| Field | Type | Required | Description |
|---|---|---|---|
| `AccountSid` | string |  |  |
| `RequestSid` | string |  |  |
| `OriginatingIpAddress` | string |  |  |
| `PartitionDate` | string |  |  |
| `Timestamp` | string |  |  |
| `ResponseData` | object |  |  |

## LogEntry

| Field | Type | Required | Description |
|---|---|---|---|
| `AccountSid` | string |  |  |
| `OriginatingIpAddress` | string |  |  |
| `PartitionDate` | string |  |  |
| `Timestamp` | string |  |  |
| `PhoneNumber` | string |  |  |
| `CountryCode` | string |  |  |
| `RequestSid` | string |  |  |
| `ResponseCode` | integer |  |  |
| `ResponseTime` | integer |  |  |
| `PackagesError` | array of `PackageError` |  |  |

## LogEntryCount

| Field | Type | Required | Description |
|---|---|---|---|
| `Amount` | integer |  |  |

## LogListResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `Logs` | array of `LogEntry` |  |  |
| `Metadata` | `Metadata` |  |  |

## Metadata

| Field | Type | Required | Description |
|---|---|---|---|
| `NextPageToken` | string |  | Token for the next page of results |
| `PreviousPageToken` | string |  | Token for the previous page of results |
| `ListKey` | string |  | Key for the list of log entries |
| `PageSize` | integer |  | Number of log entries in the current page |
| `DirectToken` | boolean |  | Indicates if the token is direct |

## PackageError

| Field | Type | Required | Description |
|---|---|---|---|
| `Package` | string |  |  |
| `ErrorCode` | string |  |  |

## lookups.v1.phone_number

| Field | Type | Required | Description |
|---|---|---|---|
| `caller_name` | object |  | The name of the phone number's owner. If `null`, that information was not available. |
| `country_code` | string |  | The [ISO country code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) for the phone number. |
| `phone_number` | string (phone-number) |  | The phone number in [E.164](https://www.twilio.com/docs/glossary/what-e164) format, which consists of a + followed by the country code and subscriber number. |
| `national_format` | string |  | The phone number, in national format. |
| `carrier` | object |  | The telecom company that provides the phone number. |
| `add_ons` | object |  | A JSON string with the results of the Add-ons you specified in the `add_ons` parameters. For the format of the object, see [Using Add-ons](https://www.twilio.com/docs/add-ons). |
| `url` | string (uri) |  | The absolute URL of the resource. |

## phone_number_enum_type

Type: string enum: landline, mobile, voip

