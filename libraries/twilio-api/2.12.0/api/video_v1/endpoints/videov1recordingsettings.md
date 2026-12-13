# Twilio - Video 1.0.0 — VideoV1RecordingSettings

## GET /v1/RecordingSettings/Default

operationId: `FetchRecordingSettings`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.recording_settings` |

## POST /v1/RecordingSettings/Default

operationId: `CreateRecordingSettings`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the resource and be shown to users in the console |
| `AwsCredentialsSid` | string |  | The SID of the stored Credential resource. |
| `EncryptionKeySid` | string |  | The SID of the Public Key resource to use for encryption. |
| `AwsS3Url` | string (uri) |  | The URL of the AWS S3 bucket where the recordings should be stored. We only support DNS-compliant URLs like `https://documentation-example-twilio-bucket/recordings`, where `recordings` is the path in which you want the recordings to be stored. This URL accepts only URI-valid characters, as described in the [RFC 3986](https://tools.ietf.org/html/rfc3986#section-2). |
| `AwsStorageEnabled` | boolean |  | Whether all recordings should be written to the `aws_s3_url`. When `false`, all recordings are stored in our cloud. |
| `EncryptionEnabled` | boolean |  | Whether all recordings should be stored in an encrypted form. The default is `false`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.recording_settings` |
