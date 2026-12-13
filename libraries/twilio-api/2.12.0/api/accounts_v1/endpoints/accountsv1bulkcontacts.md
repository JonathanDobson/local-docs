# Twilio - Accounts 1.0.0 — AccountsV1BulkContacts

## POST /v1/Contacts/Bulk

operationId: `CreateBulkContacts`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Items` | array of | yes | A list of objects where each object represents a contact's details. Each object includes the following fields: `contact_id`, which must be a string representing phone number in [E.164 format](https://www.twilio.com/docs/glossary/what-e164); `correlation_id`, a unique 32-character UUID that maps the response to the original request; `country_iso_code`, a string representing the country using the ISO format (e.g., US for the United States); and `zip_code`, a string representing the postal code. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `accounts.v1.bulk_contacts` |
