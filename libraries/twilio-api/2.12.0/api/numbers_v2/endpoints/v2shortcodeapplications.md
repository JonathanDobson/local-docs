# Twilio - Numbers 1.0.0 — V2ShortCodeApplications

## GET /v2/ShortCodes/Applications

operationId: `ListShortCodeApplications`

List Short Code Applications

list of all short code applications for an account

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `AccountSid` | query | string |  | The Account SID to filter by. |
| `IsoCountry` | query | string |  | The ISO country to filter by. |
| `Status` | query | string |  | The application status to filter by. |
| `FriendlyName` | query | string |  | The friendly name to filter by. |
| `Sid` | query | string |  | The application SID to filter by. |
| `PageSize` | query | integer |  | How many resources to return in each list page. The default is 50, and the maximum is 50. |
| `Page` | query | integer |  | The current page. |

| Response | Description | Body |
|---|---|---|
| 200 | Response schema for listing Short Code Applications. | `ShortCodeApplicationResponsePage` |

## POST /v2/ShortCodes/Applications

operationId: `CreateShortCodeApplication`

Create a new short code application

Create a new short code application for an account

Request body (application/json): `CreateShortCodeApplicationRequest`

| Response | Description | Body |
|---|---|---|
| 201 | Response schema for creating a Short Code Application. | `CreateShortCodeApplicationResponse` |

## GET /v2/ShortCodes/Applications/{sid}

operationId: `FetchShortCodeApplication`

Fetch a specific Short Code Application instance.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sid` | path | string | yes | The unique string that identifies the Short Code Application resource. |

| Response | Description | Body |
|---|---|---|
| 200 | Response schema for a single Short Code Application instance. | `ShortCodeApplication` |
