# Twilio - Video 1.0.0 — VideoV1CompositionSettings

## GET /v1/CompositionSettings/Default

operationId: `FetchCompositionSettings`

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.composition_settings` |

## POST /v1/CompositionSettings/Default

operationId: `CreateCompositionSettings`

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `FriendlyName` | string | yes | A descriptive string that you create to describe the resource and show to the user in the console |
| `AwsCredentialsSid` | string |  | The SID of the stored Credential resource. |
| `EncryptionKeySid` | string |  | The SID of the Public Key resource to use for encryption. |
| `AwsS3Url` | string (uri) |  | The URL of the AWS S3 bucket where the compositions should be stored. We only support DNS-compliant URLs like `https://documentation-example-twilio-bucket/compositions`, where `compositions` is the path in which you want the compositions to be stored. This URL accepts only URI-valid characters, as described in the [RFC 3986](https://tools.ietf.org/html/rfc3986#section-2). |
| `AwsStorageEnabled` | boolean |  | Whether all compositions should be written to the `aws_s3_url`. When `false`, all compositions are stored in our cloud. |
| `EncryptionEnabled` | boolean |  | Whether all compositions should be stored in an encrypted form. The default is `false`. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `video.v1.composition_settings` |
