# Twilio - Flex 1.0.0 — schemas

## ai_insights_enum_tag_group

Type: string enum: topics

## configuration_enum_status

The status of the Flex onboarding. Can be: `ok`, `inprogress`,`notstarted`.

Type: string enum: ok, inprogress, notstarted

## flex.v1.channel

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Channel resource and owns this Workflow. |
| `flex_flow_sid` | string |  | The SID of the Flex Flow. |
| `sid` | string |  | The unique string that we created to identify the Channel resource. |
| `user_sid` | string |  | The SID of the chat user. |
| `task_sid` | string |  | The SID of the TaskRouter Task. Only valid when integration type is `task`. `null` for integration types `studio` & `external` |
| `url` | string (uri) |  | The absolute URL of the Flex chat channel resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Flex chat channel was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Flex chat channel was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## flex.v1.configuration

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Configuration resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Configuration resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Configuration resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `attributes` | object |  | An object that contains application-specific data. |
| `status` | `configuration_enum_status` |  |  |
| `taskrouter_workspace_sid` | string |  | The SID of the TaskRouter Workspace. |
| `taskrouter_target_workflow_sid` | string |  | The SID of the TaskRouter target Workflow. |
| `taskrouter_target_taskqueue_sid` | string |  | The SID of the TaskRouter Target TaskQueue. |
| `taskrouter_taskqueues` | array of |  | The list of TaskRouter TaskQueues. |
| `taskrouter_skills` | array of |  | The Skill description for TaskRouter workers. |
| `taskrouter_worker_channels` | object |  | The TaskRouter default channel capacities and availability for workers. |
| `taskrouter_worker_attributes` | object |  | The TaskRouter Worker attributes. |
| `taskrouter_offline_activity_sid` | string |  | The TaskRouter SID of the offline activity. |
| `runtime_domain` | string |  | The URL where the Flex instance is hosted. |
| `messaging_service_instance_sid` | string |  | The SID of the Messaging service instance. |
| `chat_service_instance_sid` | string |  | The SID of the chat service this user belongs to. |
| `flex_service_instance_sid` | string |  | The SID of the Flex service instance. |
| `flex_instance_sid` | string |  | The SID of the Flex instance. |
| `ui_language` | string |  | The primary language of the Flex UI. |
| `ui_attributes` | object |  | The object that describes Flex UI characteristics and settings. |
| `ui_dependencies` | object |  | The object that defines the NPM packages and versions to be used in Hosted Flex. |
| `ui_version` | string |  | The Pinned UI version. |
| `service_version` | string |  | The Flex Service version. |
| `call_recording_enabled` | boolean |  | Whether call recording is enabled. |
| `call_recording_webhook_url` | string |  | The call recording webhook URL. |
| `crm_enabled` | boolean |  | Whether CRM is present for Flex. |
| `crm_type` | string |  | The CRM type. |
| `crm_callback_url` | string |  | The CRM Callback URL. |
| `crm_fallback_url` | string |  | The CRM Fallback URL. |
| `crm_attributes` | object |  | An object that contains the CRM attributes. |
| `public_attributes` | object |  | The list of public attributes, which are visible to unauthenticated clients. |
| `plugin_service_enabled` | boolean |  | Whether the plugin service enabled. |
| `plugin_service_attributes` | object |  | The plugin service attributes. |
| `integrations` | array of |  | A list of objects that contain the configurations for the Integrations supported in this configuration. |
| `outbound_call_flows` | object |  | The list of outbound call flows. |
| `serverless_service_sids` | array of string |  | The list of serverless service SIDs. |
| `queue_stats_configuration` | object |  | Configurable parameters for Queues Statistics. |
| `notifications` | object |  | Configurable parameters for Notifications. |
| `markdown` | object |  | Configurable parameters for Markdown. |
| `url` | string (uri) |  | The absolute URL of the Configuration resource. |
| `flex_insights_hr` | object |  | Object with enabled/disabled flag with list of workspaces. |
| `flex_insights_drilldown` | boolean |  | Setting this to true will redirect Flex UI to the URL set in flex_url |
| `flex_url` | string |  | URL to redirect to in case drilldown is enabled. |
| `channel_configs` | array of |  | Settings for different limits for Flex Conversations channels attachments. |
| `debugger_integration` | object |  | Configurable parameters for Debugger Integration. |
| `flex_ui_status_report` | object |  | Configurable parameters for Flex UI Status report. |
| `agent_conv_end_methods` | object |  | Agent conversation end methods. |
| `citrix_voice_vdi` | object |  | Citrix voice vdi configuration and settings. |
| `offline_config` | object |  | Presence and presence ttl configuration |

## flex.v1.flex_flow

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Flow resource and owns this Workflow. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `sid` | string |  | The unique string that we created to identify the Flex Flow resource. |
| `friendly_name` | string |  | The string that you assigned to describe the resource. |
| `chat_service_sid` | string |  | The SID of the chat service. |
| `channel_type` | `flex_flow_enum_channel_type` |  |  |
| `contact_identity` | string |  | The channel contact's Identity. |
| `enabled` | boolean |  | Whether the Flex Flow is enabled. |
| `integration_type` | `flex_flow_enum_integration_type` |  |  |
| `integration` | object |  | An object that contains specific parameters for the integration. |
| `long_lived` | boolean |  | When enabled, Flex will keep the chat channel active so that it may be used for subsequent interactions with a contact identity. Defaults to `false`. |
| `janitor_enabled` | boolean |  | When enabled, the Messaging Channel Janitor will remove active Proxy sessions if the associated Task is deleted outside of the Flex UI. Defaults to `false`. |
| `url` | string (uri) |  | The absolute URL of the Flex Flow resource. |

## flex.v1.flex_team

| Field | Type | Required | Description |
|---|---|---|---|
| `team_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `member_count` | integer |  |  |
| `description` | string |  |  |
| `level` | integer |  |  |
| `parent_team_sid` | string |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |
| `version` | integer |  |  |
| `account_sid` | string |  |  |
| `instance_sid` | string |  |  |
| `url` | string (uri) |  |  |

## flex.v1.flex_team_context

| Field | Type | Required | Description |
|---|---|---|---|
| `team_setup_complete` | boolean |  |  |
| `conversational_insights_enabled` | boolean |  |  |
| `historical_reporting_enabled` | boolean |  |  |

## flex.v1.flex_team_members

| Field | Type | Required | Description |
|---|---|---|---|
| `flex_user_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `email` | string |  |  |
| `worker_sid` | string |  |  |
| `team_sid` | string |  |  |
| `instance_sid` | string |  |  |
| `account_sid` | string |  |  |

## flex.v1.flex_team_owners

| Field | Type | Required | Description |
|---|---|---|---|
| `flex_user_sid` | string |  |  |
| `friendly_name` | string |  |  |
| `email` | string |  |  |
| `worker_sid` | string |  |  |
| `team_sid` | string |  |  |
| `instance_sid` | string |  |  |
| `account_sid` | string |  |  |
| `url` | string (uri) |  |  |

## flex.v1.insights_assessments

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The unique SID identifier of the Account. |
| `assessment_sid` | string |  | The SID of the assessment |
| `offset` | string |  | Offset of the conversation |
| `report` | boolean |  | The flag indicating if this assessment is part of report |
| `weight` | string |  | The weightage given to this comment |
| `agent_id` | string |  | The id of the Agent |
| `segment_id` | string |  | Segment Id of conversation |
| `user_name` | string |  | The name of the user. |
| `user_email` | string |  | The email id of the user. |
| `answer_text` | string |  | The answer text selected by user |
| `answer_id` | string |  | The id of the answer selected by user |
| `assessment` | object |  | Assessment Details associated with an assessment |
| `timestamp` | string |  |  |
| `url` | string (uri) |  |  |

## flex.v1.insights_assessments_comment

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Insights resource and owns this resource. |
| `assessment_sid` | string |  | The SID of the assessment. |
| `comment` | object |  | The comment added for assessment. |
| `offset` | string |  | The offset |
| `report` | boolean |  | The flag indicating if this assessment is part of report |
| `weight` | string |  | The weightage given to this comment |
| `agent_id` | string |  | The id of the agent. |
| `segment_id` | string |  | The id of the segment. |
| `user_name` | string |  | The name of the user. |
| `user_email` | string |  | The email id of the user. |
| `timestamp` | string |  | The timestamp when the record is inserted |
| `url` | string (uri) |  |  |

## flex.v1.insights_conversations

| Field | Type | Required | Description |
|---|---|---|---|
| `account_id` | string |  | The id of the account. |
| `conversation_id` | string |  | The unique id of the conversation |
| `segment_count` | integer |  | The count of segments for a conversation |
| `segments` | array of |  | The Segments of a conversation |

## flex.v1.insights_questionnaires

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Insights resource and owns this resource. |
| `questionnaire_sid` | string |  | The sid of this questionnaire |
| `name` | string |  | The name of this category. |
| `description` | string |  | The description of this questionnaire |
| `active` | boolean |  | The flag to enable or disable questionnaire |
| `questions` | array of |  | The list of questions with category for a questionnaire |
| `url` | string (uri) |  |  |

## flex.v1.insights_questionnaires_category

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Insights resource and owns this resource. |
| `category_sid` | string |  | The SID of the category |
| `name` | string |  | The name of this category. |
| `url` | string (uri) |  |  |

## flex.v1.insights_questionnaires_question

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Insights resource and owns this resource. |
| `question_sid` | string |  | The SID of the question |
| `question` | string |  | The question. |
| `description` | string |  | The description for the question. |
| `category` | object |  | The Category for the question. |
| `answer_set_id` | string |  | The answer_set for the question. |
| `allow_na` | boolean |  | The flag to enable for disable NA for answer. |
| `usage` | integer |  | Integer value that tells a particular question is used by how many questionnaires |
| `answer_set` | object |  | Set of answers for the question |
| `url` | string (uri) |  |  |

## flex.v1.insights_segments

| Field | Type | Required | Description |
|---|---|---|---|
| `segment_id` | string |  | To unique id of the segment |
| `external_id` | string |  | The unique id for the conversation. |
| `queue` | string |  |  |
| `external_contact` | string |  |  |
| `external_segment_link_id` | string |  | The uuid for the external_segment_link. |
| `date` | string |  | The date of the conversation. |
| `account_id` | string |  | The unique id for the account. |
| `external_segment_link` | string |  | The hyperlink to recording of the task event. |
| `agent_id` | string |  | The unique id for the agent. |
| `agent_phone` | string |  | The phone number of the agent. |
| `agent_name` | string |  | The name of the agent. |
| `agent_team_name` | string |  | The team name to which agent belongs. |
| `agent_team_name_in_hierarchy` | string |  | he team name to which agent belongs. |
| `agent_link` | string |  | The link to the agent conversation. |
| `customer_phone` | string |  | The phone number of the customer. |
| `customer_name` | string |  | The name of the customer. |
| `customer_link` | string |  | The link to the customer conversation. |
| `segment_recording_offset` | string |  | The offset value for the recording. |
| `media` | object |  | The media identifiers of the conversation. |
| `assessment_type` | object |  | The type of the assessment. |
| `assessment_percentage` | object |  | The percentage scored on the Assessments. |
| `url` | string (uri) |  |  |

## flex.v1.insights_session

| Field | Type | Required | Description |
|---|---|---|---|
| `workspace_id` | string |  | Unique ID to identify the user's workspace |
| `session_expiry` | string |  | The session expiry date and time, given in ISO 8601 format. |
| `session_id` | string |  | The unique ID for the session |
| `base_url` | string |  | The base URL to fetch reports and dashboards |
| `url` | string (uri) |  | The URL of this resource. |

## flex.v1.insights_settings_answersets

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Insights resource and owns this resource. |
| `answer_sets` | object |  | The lis of answer sets |
| `answer_set_categories` | object |  | The list of answer set categories |
| `not_applicable` | object |  | The details for not applicable answer set |
| `url` | string (uri) |  |  |

## flex.v1.insights_settings_comment

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Insights resource and owns this resource. |
| `comments` | object |  |  |
| `url` | string (uri) |  |  |

## flex.v1.insights_user_roles

| Field | Type | Required | Description |
|---|---|---|---|
| `roles` | array of string |  | Flex Insights roles for the user |
| `url` | string (uri) |  |  |

## flex.v1.instance

| Field | Type | Required | Description |
|---|---|---|---|
| `flex_instance_sid` | string |  |  |
| `account_sid` | string |  |  |
| `status` | string enum: unknown, creation-in-progress, ready, creation-failed, deletion-in-progress, deleted, deletion-failed |  |  |
| `date_created` | string (date-time) |  |  |
| `date_updated` | string (date-time) |  |  |

## flex.v1.interaction

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string created by Twilio to identify an Interaction resource, prefixed with KD. |
| `channel` | object |  | A JSON object that defines the Interaction’s communication channel and includes details about the channel. See the [Outbound SMS](https://www.twilio.com/docs/flex/developer/conversations/interactions-api/interactions#agent-initiated-outbound-interactions) and [inbound (API-initiated)](https://www.twilio.com/docs/flex/developer/conversations/interactions-api/interactions#api-initiated-contact) Channel object examples. |
| `routing` | object |  | A JSON Object representing the routing rules for the Interaction Channel. See [Outbound SMS Example](https://www.twilio.com/docs/flex/developer/conversations/interactions-api/interactions#agent-initiated-outbound-interactions) for an example Routing object. The Interactions resource uses TaskRouter for all routing functionality. All attributes in the Routing object on your Interaction request body are added “as is” to the task. For a list of known attributes consumed by the Flex UI and/or Flex Insights, see [Known Task Attributes](https://www.twilio.com/docs/flex/developer/conversations/interactions-api#task-attributes). |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |
| `interaction_context_sid` | string |  |  |
| `webhook_ttid` | string |  |  |

## flex.v1.interaction.interaction_channel

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string created by Twilio to identify an Interaction Channel resource, prefixed with UO. |
| `interaction_sid` | string |  | The unique string created by Twilio to identify an Interaction resource, prefixed with KD. |
| `type` | `interaction_channel_enum_type` |  |  |
| `status` | `interaction_channel_enum_channel_status` |  |  |
| `error_code` | integer |  | The Twilio error code for a failed channel. |
| `error_message` | string |  | The error message for a failed channel. |
| `url` | string (uri) |  |  |
| `links` | object (uri-map) |  |  |

## flex.v1.interaction.interaction_channel.interaction_channel_invite

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string created by Twilio to identify an Interaction Channel Invite resource. |
| `interaction_sid` | string |  | The Interaction SID for this Channel. |
| `channel_sid` | string |  | The Channel SID for this Invite. |
| `routing` | object |  | A JSON object representing the routing rules for the Interaction Channel. See [Outbound SMS Example](https://www.twilio.com/docs/flex/developer/conversations/interactions-api/interactions#agent-initiated-outbound-interactions) for an example Routing object. The Interactions resource uses TaskRouter for all routing functionality. All attributes in the Routing object on your Interaction request body are added “as is” to the task. For a list of known attributes consumed by the Flex UI and/or Flex Insights, see [Known Task Attributes](https://www.twilio.com/docs/flex/developer/conversations/interactions-api#task-attributes). |
| `url` | string (uri) |  |  |

## flex.v1.interaction.interaction_channel.interaction_channel_participant

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string created by Twilio to identify an Interaction Channel Participant resource. |
| `type` | `interaction_channel_participant_enum_type` |  |  |
| `interaction_sid` | string |  | The Interaction Sid for this channel. |
| `channel_sid` | string |  | The Channel Sid for this Participant. |
| `url` | string (uri) |  |  |
| `routing_properties` | object |  | The Participant's routing properties. |

## flex.v1.interaction.interaction_channel.interaction_transfer

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string created by Twilio to identify an Interaction Transfer resource. |
| `instance_sid` | string |  | The SID of the Instance associated with the Transfer. |
| `account_sid` | string |  | The SID of the Account that created the Transfer. |
| `interaction_sid` | string |  | The Interaction Sid for this channel. |
| `channel_sid` | string |  | The Channel Sid for this Transfer. |
| `execution_sid` | string |  | The Execution SID associated with the Transfer. |
| `type` | `interaction_transfer_enum_transfer_type` |  |  |
| `status` | `interaction_transfer_enum_transfer_status` |  |  |
| `from` | string |  | The SID of the Participant initiating the Transfer. |
| `to` | string |  | The SID of the Participant receiving the Transfer. |
| `note_sid` | string |  | The SID of the Note associated with the Transfer. |
| `summary_sid` | string |  | The SID of the Summary associated with the Transfer. |
| `date_created` | string (date-time) |  | The date and time when the Transfer was created. |
| `date_updated` | string (date-time) |  | The date and time when the Transfer was last updated. |
| `url` | string (uri) |  |  |

## flex.v1.plugin

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Flex Plugin resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Plugin resource and owns this resource. |
| `unique_name` | string |  | The name that uniquely identifies this Flex Plugin resource. |
| `friendly_name` | string |  | The friendly name this Flex Plugin resource. |
| `description` | string |  | A descriptive string that you create to describe the plugin resource. It can be up to 500 characters long |
| `archived` | boolean |  | Whether the Flex Plugin is archived. The default value is false. |
| `date_created` | string (date-time) |  | The date and time in GMT-7 when the Flex Plugin was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT-7 when the Flex Plugin was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Flex Plugin resource. |
| `links` | object (uri-map) |  |  |

## flex.v1.plugin.plugin_version

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Flex Plugin Version resource. |
| `plugin_sid` | string |  | The SID of the Flex Plugin resource this Flex Plugin Version belongs to. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Plugin Version resource and owns this resource. |
| `version` | string |  | The unique version of this Flex Plugin Version. |
| `plugin_url` | string (uri) |  | The URL of where the Flex Plugin Version JavaScript bundle is hosted on. |
| `changelog` | string |  | A changelog that describes the changes this Flex Plugin Version brings. |
| `private` | boolean |  | Whether the Flex Plugin Version is validated. The default value is false. |
| `archived` | boolean |  | Whether the Flex Plugin Version is archived. The default value is false. |
| `validated` | boolean |  |  |
| `date_created` | string (date-time) |  | The date and time in GMT when the Flex Plugin Version was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Flex Plugin Version resource. |

## flex.v1.plugin_archive

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Flex Plugin resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Plugin resource and owns this resource. |
| `unique_name` | string |  | The name that uniquely identifies this Flex Plugin resource. |
| `friendly_name` | string |  | The friendly name this Flex Plugin resource. |
| `description` | string |  | A descriptive string that you create to describe the plugin resource. It can be up to 500 characters long |
| `archived` | boolean |  | Whether the Flex Plugin is archived. The default value is false. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Flex Plugin was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the Flex Plugin was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Flex Plugin resource. |

## flex.v1.plugin_configuration

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Flex Plugin Configuration resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Plugin Configuration resource and owns this resource. |
| `name` | string |  | The name of this Flex Plugin Configuration. |
| `description` | string |  | The description of the Flex Plugin Configuration resource. |
| `archived` | boolean |  | Whether the Flex Plugin Configuration is archived. The default value is false. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Flex Plugin Configuration was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Flex Plugin Configuration resource. |
| `links` | object (uri-map) |  |  |

## flex.v1.plugin_configuration.configured_plugin

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that the Flex Plugin resource is installed for. |
| `configuration_sid` | string |  | The SID of the Flex Plugin Configuration that this Flex Plugin belongs to. |
| `plugin_sid` | string |  | The SID of the Flex Plugin. |
| `plugin_version_sid` | string |  | The SID of the Flex Plugin Version. |
| `phase` | integer |  | The phase this Flex Plugin would initialize at runtime. |
| `plugin_url` | string |  | The URL of where the Flex Plugin Version JavaScript bundle is hosted on. |
| `unique_name` | string |  | The name that uniquely identifies this Flex Plugin resource. |
| `friendly_name` | string |  | The friendly name of this Flex Plugin resource. |
| `description` | string |  | A descriptive string that you create to describe the plugin resource. It can be up to 500 characters long |
| `plugin_archived` | boolean |  | Whether the Flex Plugin is archived. The default value is false. |
| `version` | string |  | The latest version of this Flex Plugin Version. |
| `changelog` | string |  | A changelog that describes the changes this Flex Plugin Version brings. |
| `plugin_version_archived` | boolean |  | Whether the Flex Plugin Version is archived. The default value is false. |
| `private` | boolean |  | Whether to validate the request is authorized to access the Flex Plugin Version. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Flex Plugin was installed specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Flex Plugin resource. |

## flex.v1.plugin_configuration_archive

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Flex Plugin Configuration resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Plugin Configuration resource and owns this resource. |
| `name` | string |  | The name of this Flex Plugin Configuration. |
| `description` | string |  | The description of the Flex Plugin Configuration resource. |
| `archived` | boolean |  | Whether the Flex Plugin Configuration is archived. The default value is false. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Flex Plugin Configuration was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Flex Plugin Configuration resource. |

## flex.v1.plugin_release

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Plugin Release resource. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Plugin Release resource and owns this resource. |
| `configuration_sid` | string |  | The SID of the Plugin Configuration resource to release. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Flex Plugin Release was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Plugin Release resource. |

## flex.v1.plugin_version_archive

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  | The unique string that we created to identify the Flex Plugin Version resource. |
| `plugin_sid` | string |  | The SID of the Flex Plugin resource this Flex Plugin Version belongs to. |
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the Flex Plugin Version resource and owns this resource. |
| `version` | string |  | The unique version of this Flex Plugin Version. |
| `plugin_url` | string (uri) |  | The URL of where the Flex Plugin Version JavaScript bundle is hosted on. |
| `changelog` | string |  | A changelog that describes the changes this Flex Plugin Version brings. |
| `private` | boolean |  | Whether to inject credentials while accessing this Plugin Version. The default value is false. |
| `archived` | boolean |  | Whether the Flex Plugin Version is archived. The default value is false. |
| `date_created` | string (date-time) |  | The date and time in GMT when the Flex Plugin Version was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `url` | string (uri) |  | The absolute URL of the Flex Plugin Version resource. |

## flex.v1.provisioning_status

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | `provisioning_status_enum_status` |  |  |
| `url` | string (uri) |  | The absolute URL of the resource. |

## flex.v1.web_channel

| Field | Type | Required | Description |
|---|---|---|---|
| `account_sid` | string |  | The SID of the [Account](https://www.twilio.com/docs/iam/api/account) that created the WebChannel resource and owns this Workflow. |
| `flex_flow_sid` | string |  | The SID of the Flex Flow. |
| `sid` | string |  | The unique string that we created to identify the WebChannel resource. |
| `url` | string (uri) |  | The absolute URL of the WebChannel resource. |
| `date_created` | string (date-time) |  | The date and time in GMT when the resource was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `date_updated` | string (date-time) |  | The date and time in GMT when the resource was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## flex_flow_enum_channel_type

The channel type. One of `web`, `facebook`, `sms`, `whatsapp`, `line` or `custom`. By default, Studio’s Send to Flex widget passes it on to the Task attributes for Tasks created based on this Flex Flow. The Task attributes will be used by the Flex UI to render the respective Task as appropriate (applying channel-specific design and length limits). If `channelType` is `facebook`, `whatsapp` or `line`, the Send to Flex widget should set the Task Channel to Programmable Chat.

Type: string enum: web, sms, facebook, whatsapp, line, custom

## flex_flow_enum_integration_type

The software that will handle inbound messages. [Integration Type](https://www.twilio.com/docs/flex/developer/messaging/manage-flows#integration-types) can be: `studio`, `external`,  or `task`.

Type: string enum: studio, external, task

## flex_insights_rules_enum_metric_id

The metric this rule is associated with.

Type: string enum: Active (Now), Waiting (Now), Available Agents (Now), Offline Agents (Now), Unavailable Agents (Now), Abandoned (30 min), Abandoned (Today), Accepted (30 min), Accepted (Today), Avg. Speed of Answer (Today), Avg. Handle Time (Today), Missed Invitations (30 min)

## flex_insights_rules_enum_notify_severity

The minimum severity level that will trigger a notification.

Type: string enum: Critical, Warning

## flex_meeting_callback_events_enum_webhook_method

The Webhook Method of Global Webhook Configuration. One of `POST` or `GET`.

Type: string enum: POST, GET

## flex_meeting_callback_events_enum_webhook_type

Type: string enum: global, interaction

## insights_conversational_ai_enum_granularity

Type: string enum: days, weeks, months, quarters, years

## insights_conversational_ai_enum_name

Type: string enum: predictive_scores, channel_metrics, agent_metrics, queue_metrics, agents_csat_summary, topic_metrics, conversation_metrics, trend_metrics

## insights_conversational_ai_enum_score_id

Type: string enum: ~predicted-csat, ~agent-experience, ~customer-effort, ~multitouch-risk

## insights_conversational_ai_enum_sort_by

Type: string enum: record_count, scored_count, total, mean, scored_mean, score

## insights_conversational_ai_enum_sort_direction

Type: string enum: asc, desc

## insights_conversational_ai_enum_tier

Type: string enum: Low, High, Neutral

## insights_conversational_ai_enum_type

Type: string enum: metrics, summary, trend

## interaction_channel_app_enum_status

Type: string enum: adding, active, pausing, paused, resuming, removing, removed, errored

## interaction_channel_app_enum_type

Type: string enum: transcription, studio, copilot

## interaction_channel_enum_channel_status

The status of this channel.

Type: string enum: setup, active, failed, closed, inactive, pause, transfer

## interaction_channel_enum_status

The status of this channel.

Type: string enum: closed, wrapup

## interaction_channel_enum_type

The Interaction Channel's type. Can be: `sms`, `email`, `chat`, `whatsapp`, `web`, `messenger`, or `gbm`. 
 **Note:** These can be different from the task channel type specified in the Routing attributes. Task channel type corresponds to channel capacity while this channel type is the actual media type

Type: string enum: voice, sms, email, web, whatsapp, chat, messenger, gbm

## interaction_channel_enum_update_channel_status

Type: string enum: closed, inactive

## interaction_channel_invite_enum_action

Type: string enum: accept, decline

## interaction_channel_invite_enum_type

Type: string enum: taskrouter

## interaction_channel_participant_enum_status

Type: string enum: closed, wrapup

## interaction_channel_participant_enum_type

Participant type. Can be: `agent`, `customer`, `supervisor`, `external`, `unknown`

Type: string enum: supervisor, customer, external, agent, unknown

## interaction_transfer_enum_transfer_status

The status of the Transfer. Can be: `active`, `completed`, `failed`.

Type: string enum: active, failed, completed

## interaction_transfer_enum_transfer_type

The type of the Transfer. Can be: `cold`, `warm`.

Type: string enum: warm, cold, external

## provisioning_status_enum_status

Email Provisioning Status

Type: string enum: active, in-progress, not-configured, failed

## transfer_enum_transfer_status

Type: string enum: active, failed, completed

## transfer_enum_transfer_type

Type: string enum: warm, cold, external

## web_channel_enum_chat_status

Type: string enum: inactive

