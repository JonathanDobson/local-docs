# Twilio - Bulkexports 1.0.0 — schemas

## bulkexports.v1.export

| Field | Type | Required | Description |
|---|---|---|---|
| `resource_type` | string |  | The type of communication – Messages, Calls, Conferences, and Participants |
| `url` | string (uri) |  | The URL of this resource. |
| `links` | object (uri-map) |  | Contains a dictionary of URL links to nested resources of this Export. |

## bulkexports.v1.export.day

| Field | Type | Required | Description |
|---|---|---|---|
| `day` | string |  | The ISO 8601 format date of the resources in the file, for a UTC day |
| `size` | integer |  | The size of the day's data file in bytes |
| `create_date` | string |  | The ISO 8601 format date when resources is created |
| `friendly_name` | string |  | The friendly name specified when creating the job |
| `resource_type` | string |  | The type of communication – Messages, Calls, Conferences, and Participants |

## bulkexports.v1.export.day-instance

| Field | Type | Required | Description |
|---|---|---|---|
| `redirect_to` | string (uri) |  |  |

## bulkexports.v1.export.export_custom_job

| Field | Type | Required | Description |
|---|---|---|---|
| `friendly_name` | string |  | The friendly name specified when creating the job |
| `resource_type` | string |  | The type of communication – Messages, Calls, Conferences, and Participants |
| `start_day` | string |  | The start day for the custom export specified when creating the job |
| `end_day` | string |  | The end day for the export specified when creating the job |
| `webhook_url` | string |  | The optional webhook url called on completion of the job. If this is supplied, `WebhookMethod` must also be supplied. |
| `webhook_method` | string |  | This is the method used to call the webhook on completion of the job. If this is supplied, `WebhookUrl` must also be supplied. |
| `email` | string |  | The optional email to send the completion notification to |
| `job_sid` | string |  | The unique job_sid returned when the custom export was created |
| `details` | array of |  | The details of a job which is an object that contains an array of status grouped by `status` state. Each `status` object has a `status` string, a count which is the number of days in that `status`, and list of days in that `status`. The day strings are in the format yyyy-MM-dd. As an example, a currently running job may have a status object for COMPLETED and a `status` object for SUBMITTED each with its own count and list of days. |
| `job_queue_position` | string |  | This is the job position from the 1st in line. Your queue position will never increase. As jobs ahead of yours in the queue are processed, the queue position number will decrease |
| `estimated_completion_time` | string |  | this is the time estimated until your job is complete. This is calculated each time you request the job list. The time is calculated based on the current rate of job completion (which may vary) and your job queue position |

## bulkexports.v1.export.job

| Field | Type | Required | Description |
|---|---|---|---|
| `resource_type` | string |  | The type of communication – Messages, Calls, Conferences, and Participants |
| `friendly_name` | string |  | The friendly name specified when creating the job |
| `details` | array of |  | The details of a job which is an object that contains an array of status grouped by `status` state. Each `status` object has a `status` string, a count which is the number of days in that `status`, and list of days in that `status`. The day strings are in the format yyyy-MM-dd. As an example, a currently running job may have a status object for COMPLETED and a `status` object for SUBMITTED each with its own count and list of days. |
| `start_day` | string |  | The start time for the export specified when creating the job |
| `end_day` | string |  | The end time for the export specified when creating the job |
| `job_sid` | string |  | The job_sid returned when the export was created |
| `webhook_url` | string |  | The optional webhook url called on completion |
| `webhook_method` | string |  | This is the method used to call the webhook |
| `email` | string |  | The optional email to send the completion notification to |
| `url` | string (uri) |  |  |
| `job_queue_position` | string |  | This is the job position from the 1st in line. Your queue position will never increase. As jobs ahead of yours in the queue are processed, the queue position number will decrease |
| `estimated_completion_time` | string |  | this is the time estimated until your job is complete. This is calculated each time you request the job list. The time is calculated based on the current rate of job completion (which may vary) and your job queue position |

## bulkexports.v1.export_configuration

| Field | Type | Required | Description |
|---|---|---|---|
| `enabled` | boolean |  | If true, Twilio will automatically generate every day's file when the day is over. |
| `webhook_url` | string (uri) |  | Stores the URL destination for the method specified in webhook_method. |
| `webhook_method` | string |  | Sets whether Twilio should call a webhook URL when the automatic generation is complete, using GET or POST. The actual destination is set in the webhook_url |
| `resource_type` | string |  | The type of communication – Messages, Calls, Conferences, and Participants |
| `url` | string (uri) |  | The URL of this resource. |

## export_custom_job_enum_status

Type: string enum: ErrorDuringRun, Submitted, Running, CompletedEmptyRecords, Completed, Failed, RunningToBeDeleted, DeletedByUserRequest

## job_enum_status

Type: string enum: ErrorDuringRun, Submitted, Running, CompletedEmptyRecords, Completed, Failed, RunningToBeDeleted, DeletedByUserRequest

