# Twilio - Flex 1.0.0 — FlexV1InsightsUserRoles

## GET /v1/Insights/UserRoles

operationId: `FetchInsightsUserRoles`

This is used by Flex UI and Quality Management to fetch the Flex Insights roles for the user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Authorization` | header | string |  | The Authorization HTTP request header |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `flex.v1.insights_user_roles` |
