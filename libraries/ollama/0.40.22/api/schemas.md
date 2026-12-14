# Ollama API 0.1.0 — schemas

## BalanceResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `included` | oneOf(`IncludedBalance`, `LegacyIncludedBalance`) | yes |  |
| `purchased` | object | yes |  |

## ChatMessage

| Field | Type | Required | Description |
|---|---|---|---|
| `role` | string enum: system, user, assistant, tool | yes | Author of the message. |
| `content` | string | yes | Message text content |
| `images` | array of string |  | Optional list of inline images for multimodal models |
| `tool_calls` | array of `ToolCall` |  | Tool call requests produced by the model |

## ChatRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | yes | Model name |
| `messages` | array of `ChatMessage` | yes | Chat history as an array of message objects (each with a role and content) |
| `tools` | array of `ToolDefinition` |  | Optional list of function tools the model may call during the chat |
| `format` | oneOf(string enum: json, object) |  | Format to return a response in. Can be `json` or a JSON schema |
| `options` | `ModelOptions` |  |  |
| `stream` | boolean |  |  |
| `think` | `ThinkValue` |  |  |
| `keep_alive` | oneOf(string, number) |  | Model keep-alive duration (for example `5m` or `0` to unload immediately) |
| `logprobs` | boolean |  | Whether to return log probabilities of the output tokens |
| `top_logprobs` | integer |  | Number of most likely tokens to return at each token position when logprobs are enabled |

## ChatResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string |  | Model name used to generate this message |
| `created_at` | string (date-time) |  | Timestamp of response creation (ISO 8601) |
| `message` | object |  |  |
| `done` | boolean |  | Indicates whether the chat response has finished |
| `done_reason` | string |  | Reason the response finished |
| `total_duration` | integer |  | Total time spent generating in nanoseconds |
| `load_duration` | integer |  | Time spent loading the model in nanoseconds |
| `prompt_eval_count` | integer |  | Number of tokens in the prompt |
| `prompt_eval_cached_count` | integer |  | Number of prompt tokens read from the cache |
| `prompt_eval_duration` | integer |  | Time spent evaluating uncached prompt tokens in nanoseconds |
| `eval_count` | integer |  | Number of tokens generated in the response |
| `eval_duration` | integer |  | Time spent generating tokens in nanoseconds |
| `logprobs` | array of `Logprob` |  | Log probability information for the generated tokens when logprobs are enabled |

## ChatStreamEvent

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string |  | Model name used for this stream event |
| `created_at` | string (date-time) |  | When this chunk was created (ISO 8601) |
| `message` | object |  |  |
| `done` | boolean |  | True for the final event in the stream |

## CopyRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `source` | string | yes | Existing model name to copy from |
| `destination` | string | yes | New model name to create |

## CreateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | yes | Name for the model to create |
| `from` | string |  | Existing model to create from |
| `template` | string |  | Prompt template to use for the model |
| `renderer` | string |  | Name of the renderer for the model |
| `parser` | string |  | Name of the parser for the model |
| `files` | object |  | Source file names mapped to their SHA-256 digests. Split GGUF models must include each shard under its original split filename. |
| `draft_files` | object |  | Draft source file names mapped to their SHA-256 digests |
| `license` | oneOf(string, array of string) |  | License string or list of licenses for the model |
| `system` | string |  | System prompt to embed in the model |
| `parameters` | object |  | Key-value parameters for the model |
| `messages` | array of `ChatMessage` |  | Message history to use for the model |
| `quantize` | string |  | Quantization level to apply during import (e.g. `nvfp4`) |
| `draft_quantize` | string |  | Quantization level to apply to draft weights during import |
| `requires` | string |  | Minimum Ollama version required by the model |
| `capabilities` | array of string |  | Capabilities to add without removing inherited or inferred capabilities (e.g. `decision` for compatible decision models) |
| `stream` | boolean |  | Stream status updates |

## DeleteRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | yes | Model name to delete |

## EmbedRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | yes | Model name |
| `input` | oneOf(string, array of string) | yes | Text or array of texts to generate embeddings for |
| `truncate` | boolean |  | If true, truncate inputs that exceed the context window. If false, returns an error. |
| `dimensions` | integer |  | Number of dimensions to generate embeddings for |
| `keep_alive` | string |  | Model keep-alive duration |
| `options` | `ModelOptions` |  |  |

## EmbedResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string |  | Model that produced the embeddings |
| `embeddings` | array of array of number |  | Array of vector embeddings |
| `total_duration` | integer |  | Total time spent generating in nanoseconds |
| `load_duration` | integer |  | Load time in nanoseconds |
| `prompt_eval_count` | integer |  | Number of input tokens processed to generate embeddings |

## ErrorResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `error` | string |  | Error message describing what went wrong |

## GenerateRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | yes | Model name |
| `prompt` | string |  | Text for the model to generate a response from |
| `suffix` | string |  | Used for fill-in-the-middle models, text that appears after the user prompt and before the model response |
| `images` | array of string |  |  |
| `format` | oneOf(string, object) |  | Structured output format for the model to generate a response from. Supports either the string `"json"` or a JSON schema object. |
| `system` | string |  | System prompt for the model to generate a response from |
| `stream` | boolean |  | When true, returns a stream of partial responses |
| `think` | `ThinkValue` |  |  |
| `raw` | boolean |  | When true, returns the raw response from the model without any prompt templating |
| `keep_alive` | oneOf(string, number) |  | Model keep-alive duration (for example `5m` or `0` to unload immediately) |
| `options` | `ModelOptions` |  |  |
| `logprobs` | boolean |  | Whether to return log probabilities of the output tokens |
| `top_logprobs` | integer |  | Number of most likely tokens to return at each token position when logprobs are enabled |

## GenerateResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string |  | Model name |
| `created_at` | string |  | ISO 8601 timestamp of response creation |
| `response` | string |  | The model's generated text response |
| `thinking` | string |  | The model's generated thinking output |
| `done` | boolean |  | Indicates whether generation has finished |
| `done_reason` | string |  | Reason the generation stopped |
| `total_duration` | integer |  | Time spent generating the response in nanoseconds |
| `load_duration` | integer |  | Time spent loading the model in nanoseconds |
| `prompt_eval_count` | integer |  | Number of input tokens in the prompt |
| `prompt_eval_cached_count` | integer |  | Number of prompt tokens read from the cache |
| `prompt_eval_duration` | integer |  | Time spent evaluating uncached prompt tokens in nanoseconds |
| `eval_count` | integer |  | Number of output tokens generated in the response |
| `eval_duration` | integer |  | Time spent generating tokens in nanoseconds |
| `logprobs` | array of `Logprob` |  | Log probability information for the generated tokens when logprobs are enabled |

## GenerateStreamEvent

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string |  | Model name |
| `created_at` | string |  | ISO 8601 timestamp of response creation |
| `response` | string |  | The model's generated text response for this chunk |
| `thinking` | string |  | The model's generated thinking output for this chunk |
| `done` | boolean |  | Indicates whether the stream has finished |
| `done_reason` | string |  | Reason streaming finished |
| `total_duration` | integer |  | Time spent generating the response in nanoseconds |
| `load_duration` | integer |  | Time spent loading the model in nanoseconds |
| `prompt_eval_count` | integer |  | Number of input tokens in the prompt |
| `prompt_eval_cached_count` | integer |  | Number of prompt tokens read from the cache |
| `prompt_eval_duration` | integer |  | Time spent evaluating uncached prompt tokens in nanoseconds |
| `eval_count` | integer |  | Number of output tokens generated in the response |
| `eval_duration` | integer |  | Time spent generating tokens in nanoseconds |

## IncludedBalance

| Field | Type | Required | Description |
|---|---|---|---|
| `balance_usd` | number | yes | Remaining included credits in USD. |
| `allowance_usd` | number | yes | Included credits available for the full period in USD. |
| `period` | object | yes |  |

## LegacyBalanceLimit

| Field | Type | Required | Description |
|---|---|---|---|
| `remaining_percent` | number | yes | Percentage of the limit remaining. |
| `resets_at` | string (date-time) | yes | Next reset time in UTC. |

## LegacyIncludedBalance

| Field | Type | Required | Description |
|---|---|---|---|
| `session` | `LegacyBalanceLimit` | yes |  |
| `weekly` | `LegacyBalanceLimit` | yes |  |

## ListResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `models` | array of `ModelSummary` |  |  |

## Logprob

Log probability information for a generated token

| Field | Type | Required | Description |
|---|---|---|---|
| `token` | string |  | The text representation of the token |
| `logprob` | number |  | The log probability of this token |
| `bytes` | array of integer |  | The raw byte representation of the token |
| `top_logprobs` | array of `TokenLogprob` |  | Most likely tokens and their log probabilities at this position |

## ModelOptions

Runtime options that control text generation

| Field | Type | Required | Description |
|---|---|---|---|
| `seed` | integer |  | Random seed used for reproducible outputs |
| `temperature` | number (float) |  | Controls randomness in generation (higher = more random) |
| `top_k` | integer |  | Limits next token selection to the K most likely |
| `top_p` | number (float) |  | Cumulative probability threshold for nucleus sampling |
| `min_p` | number (float) |  | Minimum probability threshold for token selection |
| `stop` | oneOf(string, array of string) |  | Stop sequences that will halt generation |
| `num_ctx` | integer |  | Context length size (number of tokens) |
| `num_predict` | integer |  | Maximum number of tokens to generate |

## ModelSummary

Summary information for a locally available model

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | Model name |
| `model` | string |  | Model name |
| `remote_model` | string |  | Name of the upstream model, if the model is remote |
| `remote_host` | string |  | URL of the upstream Ollama host, if the model is remote |
| `modified_at` | string |  | Last modified timestamp in ISO 8601 format |
| `size` | integer |  | Total size of the model on disk in bytes |
| `digest` | string |  | SHA256 digest identifier of the model contents |
| `details` | object |  | Additional information about the model's format and family |

## Ps

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string |  | Name of the running model |
| `model` | string |  | Name of the running model |
| `size` | integer |  | Size of the model in bytes |
| `digest` | string |  | SHA256 digest of the model |
| `details` | object |  | Model details such as format and family |
| `expires_at` | string |  | Time when the model will be unloaded |
| `size_vram` | integer |  | VRAM usage in bytes |
| `context_length` | integer |  | Context length for the running model |

## PsResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `models` | array of `Ps` |  | Currently running models |

## PullRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | yes | Name of the model to download |
| `insecure` | boolean |  | Allow downloading over insecure connections |
| `stream` | boolean |  | Stream progress updates |

## PushRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | yes | Name of the model to publish |
| `insecure` | boolean |  | Allow publishing over insecure connections |
| `stream` | boolean |  | Stream progress updates |

## ShowRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | yes | Model name to show |
| `verbose` | boolean |  | If true, includes large verbose fields in the response. |

## ShowResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `thinking` | `Thinking` |  |  |
| `parameters` | string |  | Model parameter settings serialized as text |
| `license` | string |  | All license text for the model, with multiple licenses joined by newlines. Use `licenses` instead. |
| `licenses` | array of string |  | One entry per license layer, in manifest order (for example, a base model and a draft model from different publishers) |
| `modified_at` | string |  | Last modified timestamp in ISO 8601 format |
| `details` | object |  | High-level model details |
| `template` | string |  | The template used by the model to render prompts |
| `renderer` | string |  | The effective chat renderer of the model (aliases resolved), when one is set |
| `parser` | string |  | The output parser configured on the model, when one is set |
| `template_source` | string |  | Where the chat prompt actually comes from; one of `renderer_parser`, `renderer`, `parser` (a Go renderer runs and any packaged template is inert), `harmony`, `go_template`, `gguf_chat_template` (the runner renders the GGUF's embedded jinja), or `none` |
| `capabilities` | array of string |  | List of supported features |
| `model_info` | object |  | Additional model metadata |

## StatusEvent

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | string |  | Human-readable status message |
| `digest` | string |  | Content digest associated with the status, if applicable |
| `total` | integer |  | Total number of bytes expected for the operation |
| `completed` | integer |  | Number of bytes transferred so far |

## StatusResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `status` | string |  | Current status message |

## SystemOneChoiceAnswer

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: choice | yes |  |
| `choice` | string | yes | Option key with the highest probability. Ties follow the model's option order. |
| `probabilities` | `SystemOneProbabilities` | yes |  |
| `confidence` | `SystemOneConfidence` | yes |  |

## SystemOneChoiceQuestion

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: choice | yes |  |
| `instructions` | `SystemOneContent` | yes |  |
| `criteria` | object | yes | Option keys mapped to descriptions, or null for a bare label. Keys must not be blank; ties follow the model's option order. The option limit depends on the model. |

## SystemOneConfidence

Distribution concentration, calculated as 1 - H(p) / ln(N), where H(p) is entropy and N is the candidate count. Zero means uniform probabilities; values near 1 mean one candidate dominates. Not calibrated correctness.

Type: number

## SystemOneContent

A nonempty string, or an object or array serialized as JSON text. Not interpreted as chat messages or multimodal input.

Type: oneOf(string, object, array of )

## SystemOneNoulAnswer

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: noul | yes |  |
| `noul` | number | yes | Probability of true among the false and true candidates. This is a number, not a Boolean. |

## SystemOneNoulQuestion

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: noul | yes |  |
| `instructions` | `SystemOneContent` | yes |  |
| `criteria` | object |  | Optional descriptions for the two outcomes. Omitted entries use model-specific defaults. |

## SystemOneProbabilities

Probabilities normalized over the supplied candidates, summing to 1 subject to floating-point precision.

Type: object

## SystemOneRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | yes | Model trained for System One, such as nimble, or clef:cloud for Ollama's cloud. |
| `state` | `SystemOneContent` | yes |  |
| `images` | array of string (byte) |  | Base64-encoded images shared by all questions, in request order. Requires a model with vision, such as Clef. Models with audio input also accept WAV clips here. URLs and data URLs are not supported. |
| `questions` | object | yes | Named questions about the shared state. Answers are not passed to later questions. Cloud models accept names of up to 100 ASCII letters, digits, `_`, `.`, or `-`. |
| `keep_alive` | oneOf(string, number) |  | How long to keep the model loaded after the request, as a duration string (such as 5m) or seconds. Zero unloads after the request; a negative value keeps it loaded. Defaults to the server's keep-alive setting (5m unless configured otherwise). |

## SystemOneResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `model` | string | yes | Model name from the request. |
| `answers` | object | yes | Answers keyed by the question names in the request. |
| `usage` | object | yes |  |

## SystemOneScoreAnswer

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: score | yes |  |
| `score` | number | yes | Probability-weighted average of the zero-based criterion indices, from 0 to the number of criteria minus 1. Not rounded to a level or normalized to 0–1. |
| `legend` | object | yes | Zero-based indices as string keys mapped to the criterion descriptions. |
| `probabilities` | `SystemOneProbabilities` | yes | Probabilities keyed by zero-based criterion indices as strings. |
| `confidence` | `SystemOneConfidence` | yes |  |

## SystemOneScoreQuestion

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: score | yes |  |
| `instructions` | `SystemOneContent` | yes |  |
| `criteria` | array of string | yes | Descriptions ordered from the lowest score (index 0) to the highest. Defines a scale from 0 to the number of criteria minus 1. |

## ThinkValue

Controls a model's thinking output. Use `/api/show` to discover the supported values and default for the selected model. `true` requests thinking, `false` requests no thinking output, and `null` uses the model default. String values are model-defined; supported names must match `/api/show` exactly. Numbers are not supported.

Type: oneOf(boolean, string, null)

## Thinking

Thinking controls advertised by a model. Models without thinking metadata omit this field.

| Field | Type | Required | Description |
|---|---|---|---|
| `values` | array of oneOf(boolean, string) | yes | Values explicitly supported by the model's `think` request field. Booleans represent on/off controls and strings represent model-defined levels. An array containing only `false` identifies a model without thinking support. |
| `default` | oneOf(boolean, string) | yes | Value used when `think` is not set. For models that use this metadata for named thinking levels, unsupported names resolve to this default. |

## TokenLogprob

Log probability information for a single token alternative

| Field | Type | Required | Description |
|---|---|---|---|
| `token` | string |  | The text representation of the token |
| `logprob` | number |  | The log probability of this token |
| `bytes` | array of integer |  | The raw byte representation of the token |

## ToolCall

| Field | Type | Required | Description |
|---|---|---|---|
| `function` | object |  |  |

## ToolDefinition

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string enum: function | yes | Type of tool (always `function`) |
| `function` | object | yes |  |

## UsageBucket

Type: allOf(`UsageSummary`, object)

## UsageGroup

Type: allOf(`UsageMetrics`, object)

## UsageMetrics

| Field | Type | Required | Description |
|---|---|---|---|
| `request_count` | integer | yes | Number of recorded requests. |
| `usage_usd` | number |  | Total value of the requests in USD, including usage covered by your plan and usage paid from purchased credits. |
| `input_tokens` | integer |  | Recorded input tokens, including cached input tokens. |
| `cached_input_tokens` | integer |  | Recorded input tokens read from cache, already included in input_tokens. |
| `output_tokens` | integer |  | Recorded output tokens. |

## UsageResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `range` | string enum: 24h, 7d, 30d | yes | Selected time range. |
| `scope` | string enum: self, team | yes | Selected usage scope. |
| `granularity` | string enum: hour, day | yes | Set automatically: hour for 24h, day for 7d and 30d. |
| `group_by` | string enum: model |  | Selected grouping. Present when group_by is requested. |
| `from` | string (date-time) | yes | Start of the range in UTC, inclusive. |
| `until` | string (date-time) | yes | End of the range in UTC, exclusive. |
| `totals` | `UsageSummary` | yes | Usage across the entire range, including groups in the remainder. |
| `buckets` | array of `UsageBucket` | yes | Usage in chronological order, including buckets with no recorded requests. |

## UsageSummary

Type: allOf(`UsageMetrics`, object)

## VersionResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `version` | string |  | Version of Ollama |

## WebFetchRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `url` | string (uri) | yes | The URL to fetch |

## WebFetchResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `title` | string |  | Title of the fetched page |
| `content` | string |  | Extracted page content |
| `links` | array of string (uri) |  | Links found on the page |

## WebSearchRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `query` | string | yes | Search query string |
| `max_results` | integer |  | Maximum number of results to return |

## WebSearchResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `results` | array of `WebSearchResult` |  | Array of matching search results |

## WebSearchResult

| Field | Type | Required | Description |
|---|---|---|---|
| `title` | string |  | Page title of the result |
| `url` | string (uri) |  | Resolved URL for the result |
| `content` | string |  | Extracted text content snippet |

