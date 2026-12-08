# Twilio - Serverless 1.0.0 — schemas

## asset_version_enum_visibility

The access control that determines how the Asset Version resource can be accessed. Can be:  `public`, `protected`, or `private`.

Type: string enum: public, private, protected

## build_enum_runtime

The Runtime version that will be used to run the Build resource when it is deployed.

Type: string enum: node8, node10, node12, node14, node16, node18, node20, node22, node24

## build_enum_status

The status of the Build. Can be: `building`, `completed`, or `failed`.

Type: string enum: building, completed, failed

## build_status_enum_status

The status of the Build. Can be: `building`, `completed`, or `failed`.

Type: string enum: building, completed, failed

## function_version_enum_visibility

The access control that determines how the Function Version resource can be accessed. Can be: `public`, `protected`, or `private`.

Type: string enum: public, private, protected

## serverless.v1.service

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Service resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Service resource. |
| `friendly_name` | string |  | The string that you assigned to describe the Service resource. |
| `unique_name` | string |  | A user-defined string that uniquely identifies the Service resource. It can be used in place of the Service resource's `sid` in the URL to address the Service resource. |
| `include_credentials` | boolean |  | Whether to inject Account credentials into a function invocation context. |
| `ui_editable` | boolean |  | Whether the Service resource's properties and subresources can be edited via the UI. |
| `domain_base` | string |  | The base domain name for this Service, which is a combination of the unique name and a randomly generated string. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Service resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Service resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Service resource. |
| `links` | object (uri-map) |  | The URLs of the Service's nested resources. |

## serverless.v1.service.asset

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Asset resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Asset resource. |
| `service_sid` | string |  | The SID of the Service that the Asset resource is associated with. |
| `friendly_name` | string |  | The string that you assigned to describe the Asset resource. It can be a maximum of 255 characters. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Asset resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Asset resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Asset resource. |
| `links` | object (uri-map) |  | The URLs of the Asset resource's nested resources. |

## serverless.v1.service.asset.asset_version

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Asset Version resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Asset Version resource. |
| `service_sid` | string |  | The SID of the Service that the Asset Version resource is associated with. |
| `asset_sid` | string |  | The SID of the Asset resource that is the parent of the Asset Version. |
| `path` | string |  | The URL-friendly string by which the Asset Version can be referenced. It can be a maximum of 255 characters. All paths begin with a forward slash ('/'). If an Asset Version creation request is submitted with a path not containing a leading slash, the path will automatically be prepended with one. |
| `visibility` | `asset_version_enum_visibility` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the Asset Version resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Asset Version resource. |

## serverless.v1.service.build

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Build resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Build resource. |
| `service_sid` | string |  | The SID of the Service that the Build resource is associated with. |
| `status` | `build_enum_status` |  |  |
| `asset_versions` | array of |  | The list of Asset Version resource SIDs that are included in the Build. |
| `function_versions` | array of |  | The list of Function Version resource SIDs that are included in the Build. |
| `dependencies` | array of |  | A list of objects that describe the Dependencies included in the Build. Each object contains the `name` and `version` of the dependency. |
| `runtime` | `build_enum_runtime` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the Build resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Build resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Build resource. |
| `links` | object (uri-map) |  |  |

## serverless.v1.service.build.build_status

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Build resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Build resource. |
| `service_sid` | string |  | The SID of the Service that the Build resource is associated with. |
| `status` | `build_status_enum_status` |  |  |
| `url` | string (uri) |  | The absolute URL of the Build Status resource. |

## serverless.v1.service.build.build_status_details

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Build resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Build resource. |
| `service_sid` | string |  | The SID of the Service that the Build resource is associated with. |
| `status` | `build_status_enum_status` |  |  |
| `error_code` | integer |  | The code of the error that failed the build. Only present when `status` is `failed`, otherwise `null`. See the [Twilio error codes](https://www.twilio.com/docs/api/errors) for the meaning of each code. |
| `error_message` | string |  | A message that describes why the build failed. Only present when `status` is `failed`, otherwise `null`. It does not include stack traces or internal paths. |
| `url` | string (uri) |  | The absolute URL of the Build Status Details resource. |

## serverless.v1.service.environment

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Environment resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Environment resource. |
| `service_sid` | string |  | The SID of the Service that the Environment resource is associated with. |
| `build_sid` | string |  | The SID of the build deployed in the environment. |
| `unique_name` | string |  | A user-defined string that uniquely identifies the Environment resource. |
| `domain_suffix` | string |  | A URL-friendly name that represents the environment and forms part of the domain name. |
| `domain_name` | string |  | The domain name for all Functions and Assets deployed in the Environment, using the Service unique name, a randomly-generated Service suffix, and an optional Environment domain suffix. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Environment resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Environment resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Environment resource. |
| `links` | object (uri-map) |  | The URLs of the Environment resource's nested resources. |

## serverless.v1.service.environment.deployment

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Deployment resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Deployment resource. |
| `service_sid` | string |  | The SID of the Service that the Deployment resource is associated with. |
| `environment_sid` | string |  | The SID of the Environment for the Deployment. |
| `build_sid` | string |  | The SID of the Build for the deployment. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Deployment resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Deployment resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Deployment resource. |

## serverless.v1.service.environment.log

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Log resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Log resource. |
| `service_sid` | string |  | The SID of the Service that the Log resource is associated with. |
| `environment_sid` | string |  | The SID of the environment in which the log occurred. |
| `build_sid` | string |  | The SID of the build that corresponds to the log. |
| `deployment_sid` | string |  | The SID of the deployment that corresponds to the log. |
| `function_sid` | string |  | The SID of the function whose invocation produced the log. |
| `request_sid` | string |  | The SID of the request associated with the log. |
| `level` | string |  | The log level. |
| `message` | string |  | The log message. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Log resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Log resource. |

## serverless.v1.service.environment.variable

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Variable resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Variable resource. |
| `service_sid` | string |  | The SID of the Service that the Variable resource is associated with. |
| `environment_sid` | string |  | The SID of the Environment in which the Variable exists. |
| `key` | string |  | A string by which the Variable resource can be referenced. |
| `value` | string |  | A string that contains the actual value of the Variable. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Variable resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Variable resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Variable resource. |

## serverless.v1.service.function

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Function resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Function resource. |
| `service_sid` | string |  | The SID of the Service that the Function resource is associated with. |
| `friendly_name` | string |  | The string that you assigned to describe the Function resource. It can be a maximum of 255 characters. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Function resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Function resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Function resource. |
| `links` | object (uri-map) |  | The URLs of nested resources of the Function resource. |

## serverless.v1.service.function.function_version

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Function Version resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Function Version resource. |
| `service_sid` | string |  | The SID of the Service that the Function Version resource is associated with. |
| `function_sid` | string |  | The SID of the Function resource that is the parent of the Function Version resource. |
| `path` | string |  | The URL-friendly string by which the Function Version resource can be referenced. It can be a maximum of 255 characters. All paths begin with a forward slash ('/'). If a Function Version creation request is submitted with a path not containing a leading slash, the path will automatically be prepended with one. |
| `visibility` | `function_version_enum_visibility` |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the Function Version resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Function Version resource. |
| `links` | object (uri-map) |  |  |

## serverless.v1.service.function.function_version.function_version_content

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Function Version resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Function Version resource. |
| `service_sid` | string |  | The SID of the Service that the Function Version resource is associated with. |
| `function_sid` | string |  | The SID of the Function that is the parent of the Function Version. |
| `content` | string |  | The content of the Function Version resource. |
| `url` | string (uri) |  |  |

