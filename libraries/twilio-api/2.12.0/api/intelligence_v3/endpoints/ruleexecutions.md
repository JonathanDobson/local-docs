# Twilio Conversational Intelligence API v3 — RuleExecutions

## POST /v3/RuleExecutions

operationId: `CreateRuleExecution`

On-demand Rule execution

Resolves the given configuration, rule, and conversation, derives the memoryStoreId from the conversation's configuration. Then executes the rule on the conversation. Optionally, `rule.operators[]` can be provided to override specific operator parameters for this execution only; the stored rule configuration is not modified.

Request body (application/json): object

| Field | Type | Required | Description |
|---|---|---|---|
| `intelligenceConfigurationId` | allOf(`IntelligenceConfigurationTtid`) | yes | The Intelligence Configuration identifier to execute the Rule within. |
| `ruleId` | allOf(`IntelligenceConfigurationRuleTtid`) | yes | The rule identifier to execute within the selected Intelligence Configuration. |
| `conversationId` | allOf(`ConversationTtid`) | yes | The Conversation identifier to execute the Rule against. |
| `rule` | `RuleOverride` |  |  |

| Response | Description | Body |
|---|---|---|
| 202 | Rule execution queued. |  |
| 400 | The request is malformed: the request body fails schema validation (a required field is missing, or a field does not match its expected pattern) or the request body is not valid JSON. For RuleExecutions creation with `rule` overrides: `rule.operators` is missing, an operator `id` in `rule.operators` does not exist in the stored rule, a parameter name is not defined by the operator, a parameter value provided for an operator override is invalid for that parameter, or a required parameter with no default is left blank. | object |
| 404 | For RuleExecutions creation: the intelligenceConfigurationId does not resolve to an existing Intelligence Configuration, the ruleId does not exist within that configuration, or the conversationId does not resolve to an existing conversation. | object |
| 422 | The request references valid resources, but the request cannot be processed as given. For RuleExecutions creation: the configuration and conversation resolved successfully, but no memoryStoreId could be derived from the conversation's configuration, so the rule execution cannot be built. | object |
| 429 | The Account has exceeded the allowed request rate for this endpoint. The X-RateLimit-Reset header indicates when the rate limit window resets. | object |
| 500 | An unexpected error prevented the request from being processed. For RuleExecutions creation, this includes failures resolving the configuration, rule, or conversation that are not classified as not-found errors. | object |
