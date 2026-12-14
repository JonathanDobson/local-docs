# Ollama 0.40.22 — overview

Ollama runs open large language models and embedding models on your own
machine (or in Ollama's cloud) behind a local HTTP server on port 11434, with a
CLI (`ollama run`, `ollama pull`, `ollama ps`…) and a native REST API plus
OpenAI- and Anthropic-compatible endpoints. This set is the official
documentation from the `docs/` folder of `github.com/ollama/ollama` at tag
**v0.40.22** (the Mintlify source of docs.ollama.com), the OpenAPI spec from the
same tag, and GitHub release notes for v0.40.0–v0.40.22 plus the first stable
release of each 0.30–0.35 line.

## Layout

- `content/*.mdx` — top-level guides: `index`, `quickstart`, `cli`,
  `modelfile`, `template`, `context-length`, `faq`, `gpu`, `troubleshooting`,
  `import`, installs (`linux`, `macos`, `windows`, `docker`), `cloud`.
- `content/api/` — API reference prose: `introduction`, `authentication`,
  `streaming`, `usage`, `errors`, `openai-compatibility`,
  `anthropic-compatibility`, `cloud-usage`, `balance`.
- `content/api.md` — the older single-page REST reference. Still the most
  detailed parameter lists for every `/api/*` endpoint, including the
  superseded `/api/embeddings`.
- `content/capabilities/` — feature guides: `embeddings`, `streaming`,
  `thinking`, `structured-outputs`, `tool-calling`, `vision`, `speech`,
  `web-search`, `decision` (decision models via `/v1/systemone`).
- `content/cloud/` — Ollama cloud models, API, usage, FAQ.
- `content/integrations/` — setting up third-party tools (Claude Code, Codex,
  VS Code, JetBrains, n8n, Zed…) against Ollama.
- `content/development.md` — building Ollama from source.
- `content/release-notes/v*.md` — one GitHub release per file.
- `api/openapi.yaml` — the OpenAPI 3.1 spec (unchanged). Generated from it:
  `api/endpoints/untagged.md` (all 17 operations, one page — the spec has no
  tags) and `api/schemas.md` (request/response models, e.g. `EmbedRequest`,
  `ModelOptions`, `ErrorResponse`).

## Where to look for…

- **Embeddings with `/api/embed`** — `content/capabilities/embeddings.mdx`
  (single input, batching by passing an array of strings to `input`, and the
  note that `/api/embed` returns L2-normalized, unit-length vectors);
  `content/api.md` "Generate Embeddings" for every field: `model`, `input`
  (string, list, or multimodal objects with `text`/`image`/`audio`),
  `truncate` (defaults to `true`; `false` returns an error when the context
  length is exceeded), `options`, `keep_alive` (default `5m`), `dimensions`;
  `api/schemas.md` `EmbedRequest` / `EmbedResponse`. The old
  `POST /api/embeddings` (`prompt` field) is marked "superseded by
  `/api/embed`" in `content/api.md`. CLI: `content/cli.mdx` "Generate
  embeddings".
- **OpenAI-compatible `/v1/embeddings`** — `content/api/openai-compatibility.mdx`
  "`/v1/embeddings`": `input` as string or array of strings (token arrays not
  supported), `encoding format`, `dimensions`; `user` unsupported. Same page:
  `/v1/chat/completions`, `/v1/completions`, `/v1/models`, Responses API, and
  "Setting the local context size" (the OpenAI API can't set it; use a
  Modelfile with `PARAMETER num_ctx`).
- **Concurrency and keep-alive** — `content/faq.mdx` "How does Ollama handle
  concurrent requests?" (`OLLAMA_MAX_LOADED_MODELS`, default 3 × number of GPUs
  or 3 for CPU; `OLLAMA_NUM_PARALLEL`, default 1 except MLX on Metal;
  `OLLAMA_MAX_QUEUE`, default 512, then `503`), and "How do I keep a model
  loaded in memory or make it unload immediately?" (default 5 minutes;
  `keep_alive` as duration string, seconds, negative = forever, `0` = unload;
  `OLLAMA_KEEP_ALIVE` server-wide; the API parameter overrides it).
- **Bind address, `OLLAMA_HOST`, `OLLAMA_ORIGINS`** — `content/faq.mdx`
  "How do I configure Ollama server?" (setting env vars on Mac with
  `launchctl`, Linux via `systemctl edit ollama`, Windows), "How can I expose
  Ollama on my network?" (binds 127.0.0.1 port 11434 by default), "How can I
  allow additional web origins to access Ollama?" (`OLLAMA_ORIGINS`), plus
  proxy, ngrok and Cloudflare Tunnel sections. `content/linux.mdx`
  "Customizing" for the systemd override file.
- **Context length** — `content/context-length.mdx` (VRAM-based defaults,
  `OLLAMA_CONTEXT_LENGTH`, checking the `CONTEXT` column of `ollama ps`);
  `content/faq.mdx` "How can I specify the context window size?" (`num_ctx` in
  `options`, `/set parameter num_ctx`); `content/modelfile.mdx` "Valid
  Parameters and Values". Note the two pages disagree on the default (see
  Version notes).
- **Errors** — `content/api/errors.mdx` (status codes, `{"error": …}` body,
  errors mid-stream arrive as an NDJSON object without changing the status);
  per-endpoint error responses in `api/endpoints/untagged.md`; server logs and
  `OLLAMA_DEBUG=1` in `content/troubleshooting.mdx`.
- **Running in Docker** — `content/docker.mdx` (CPU only, NVIDIA via the
  NVIDIA Container Toolkit and `--gpus=all`, AMD via the `ollama/ollama:rocm`
  tag, Vulkan, `docker exec -it ollama ollama run …`); `content/faq.mdx` for
  proxies and GPU in Docker; `content/troubleshooting.mdx` for containers that
  fall back to CPU (cgroup driver).
- **GPU selection and support** — `content/gpu.mdx`: NVIDIA
  `CUDA_VISIBLE_DEVICES` (UUIDs from `nvidia-smi -L` are more reliable; an
  invalid ID such as `-1` forces CPU), AMD `ROCR_VISIBLE_DEVICES` and overrides,
  Metal, Vulkan `GGML_VK_VISIBLE_DEVICES` / `OLLAMA_VULKAN=0`. Multi-GPU loading
  and Flash Attention (`OLLAMA_FLASH_ATTENTION`), K/V cache quantization
  (`OLLAMA_KV_CACHE_TYPE`, default `f16`) are in `content/faq.mdx`.
- **Native chat/generate API** — `api/endpoints/untagged.md` and
  `api/schemas.md` (`GenerateRequest`, `ChatRequest`, `ModelOptions`);
  `content/api.md` for parameter prose and examples; `/api/tags`, `/api/ps`,
  `/api/show`, `/api/pull` likewise.
- **Install** — `content/linux.mdx` (install script, manual install, systemd
  service, updating, specific versions, logs, uninstall), `content/macos.mdx`,
  `content/windows.mdx`, `content/docker.mdx`.
- **Modelfile and importing models** — `content/modelfile.mdx` (FROM,
  PARAMETER, TEMPLATE, SYSTEM, MESSAGE, CAPABILITY, REQUIRES),
  `content/template.mdx`, `content/import.mdx` (Safetensors, GGUF).
- **CLI** — `content/cli.mdx` (`ollama run`, `ollama launch`, embeddings,
  decision and speech models).
- **Cloud and API keys** — `content/api/authentication.mdx`
  (`OLLAMA_API_KEY`, `Authorization: Bearer`), `content/cloud/`,
  `content/faq.mdx` "How do I disable Ollama's cloud features?"
  (`OLLAMA_NO_CLOUD=1`).

## Version notes (0.30 – 0.40.22, from `content/release-notes/`)

- **0.30.0** — adds a llama.cpp-based engine alongside MLX on Apple Silicon,
  opening up GGUF models from Hugging Face. Known issue: `nomic-embed-text` now
  lowercases inputs per its model card (earlier versions preserved case), so
  embeddings differ from older versions.
- **0.32.0** — running bare `ollama` launches an interactive agent; Codex App
  integration renamed to ChatGPT (`ollama launch chatgpt`).
- **0.33.0** — Claude Desktop gateway support; prefill/KV-cache restore fixes.
- **0.34.0** — Ollama models in ChatGPT Desktop; OpenAI-compatible client tool
  search and response compaction.
- **0.35.0 / 0.35.1** — decision models via `/v1/systemone` (Nimble, Tev1,
  then Clef / Clef Flash with images); deprecated `typical_p` now logs a
  warning instead of failing.
- **0.40.0** — on Apple Silicon, architectures the MLX runtime supports run on
  MLX by default; first MLX embedding model `embeddinggemma-2`.
- **0.40.2** — models pulled with earlier versions are upgraded in the
  background on first run; the originals are kept as backups (downgrading below
  0.40 means re-pulling).
- **0.40.3** — background model upgrade paused for embedding and other
  requests' performance. **0.40.4** — multimodal embeddings through
  llama-server.
- **0.40.14** — OpenAI-compatible endpoints no longer override a model's
  packaged sampler defaults (`temperature`/`top_p`). **0.40.16** —
  `/v1/responses` respects `truncation` and no longer truncates silently.
- **0.40.18** — llama.cpp bump and JetPack 5 support removed.
- **0.40.22** — `deepseek-v4.1-flash` locally on Apple hardware; EmbeddingGemma 2
  image embeddings use the reference 280-token budget.
- **Inconsistencies in the docs themselves:** `content/faq.mdx` says the
  default context window is 4096 tokens, while `content/context-length.mdx`
  gives VRAM-based defaults (< 24 GiB: 4k, 24–48 GiB: 32k, ≥ 48 GiB: 256k).
  `content/docker.mdx` still mentions `JETSON_JETPACK=5`.

## Search tips

- Server settings are all environment variables named `OLLAMA_*`, set on the
  server process (`ollama serve`, the systemd unit, `launchctl setenv`), not in
  a config file; the FAQ is the main reference for them.
- Model runtime parameters (`num_ctx`, `temperature`, `seed`…) are called
  "options" in the API and "PARAMETER" in a Modelfile; the full list is in
  `content/modelfile.mdx` "Valid Parameters and Values" and `api/schemas.md`
  `ModelOptions`.
- Streaming responses are NDJSON (`application/x-ndjson`); `stream: false`
  returns a single object.
- "MLX" (Apple's framework) and "llama.cpp" / "llama-server" are the two
  inference engines the release notes refer to; "ggml" is the older runner.
- Decision models are called "System One" in the API (`/v1/systemone`).
