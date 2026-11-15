# Ollama 0.40.16

Ollama runs large language models on your own machine (macOS, Linux, Windows,
Docker) behind a local HTTP server on port 11434, and can also call models in
Ollama's cloud (`https://ollama.com/api`, with an API key). This set is the
`docs/` folder of `github.com/ollama/ollama` at release tag **v0.40.16**
(commit `d63b702`), which is the source of docs.ollama.com, plus the repo's
OpenAPI 3.1 spec and the GitHub release notes for every stable v0.40.x release.

## Layout

| Path | What it holds |
|---|---|
| `content/index.mdx`, `quickstart.mdx`, `cloud.mdx` | Getting started; local vs cloud models |
| `content/capabilities/` | Streaming, thinking, structured outputs, decision (System One), vision, embeddings, speech, tool calling, web search |
| `content/cli.mdx` | CLI reference (`ollama run`, `launch`, `pull`, `create`, `ps`, `serve`, ...) |
| `content/modelfile.mdx`, `template.mdx` | Modelfile reference and chat-template syntax |
| `content/context-length.mdx` | Default context sizes and how to change them |
| `content/linux.mdx`, `macos.mdx`, `windows.mdx`, `docker.mdx` | Install, service setup, updating, uninstall |
| `content/import.mdx` | Importing Safetensors / GGUF models |
| `content/faq.mdx` | Server config via env vars, proxies, network exposure, model storage, keep-alive, concurrency, flash attention, K/V cache quantization |
| `content/gpu.mdx` | Hardware support: Nvidia, AMD Radeon, Apple Metal, Vulkan, GPU selection |
| `content/troubleshooting.mdx` | Logs, LLM libraries, GPU discovery problems, Docker, Windows terminal errors |
| `content/development.md` | Building from source (cmake backends, MLX) |
| `content/integrations/` | Using Ollama from Claude Code, Codex, OpenCode, VS Code, JetBrains, Xcode, Zed, n8n, marimo, etc. |
| `content/api/` | API Reference guide pages: introduction (base URLs), authentication, streaming, usage, errors, OpenAI compatibility, Anthropic compatibility, cloud usage, balance |
| `content/api.md` | Older single-page REST reference, still shipped upstream; detailed field lists and examples for `/api/generate`, `/api/chat`, `/api/create`, etc. |
| `content/release-notes/` | GitHub release notes, `v0.40.0.md` ... `v0.40.16.md` |
| `api/openapi.yaml` | The OpenAPI 3.1 spec (source of truth for the live endpoint pages) |
| `api/endpoints/untagged.md`, `api/schemas.md` | Generated from the spec: all 17 operations, 56 schemas |

## Where to look for...

- **Install / start the server** — `content/linux.mdx` (systemd service, manual install, ROCm/CUDA), `macos.mdx`, `windows.mdx`, `docker.mdx`; `ollama serve` in `cli.mdx`.
- **Server configuration (env vars)** — `content/faq.mdx` "How do I configure Ollama server?": `OLLAMA_HOST`, `OLLAMA_MODELS`, `OLLAMA_ORIGINS`, `OLLAMA_KEEP_ALIVE`, `OLLAMA_NUM_PARALLEL`, `OLLAMA_MAX_QUEUE`, `OLLAMA_MAX_LOADED_MODELS`, `OLLAMA_FLASH_ATTENTION`, `OLLAMA_KV_CACHE_TYPE`.
- **Context window** — `content/context-length.mdx` (VRAM-based defaults, `OLLAMA_CONTEXT_LENGTH`), `num_ctx` in `faq.mdx` and `modelfile.mdx`.
- **REST API endpoints and fields** — `api/endpoints/untagged.md` + `api/schemas.md` (from the spec), `content/api.md` for prose and examples; base URLs in `content/api/introduction.mdx`.
- **Auth / cloud** — `content/api/authentication.mdx` (API keys, `OLLAMA_API_KEY`, signing in), `content/cloud.mdx`, `content/api/cloud-usage.mdx`.
- **OpenAI SDK compatibility** — `content/api/openai-compatibility.mdx` (`/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/models`, `/v1/audio/*`, supported fields).
- **Anthropic SDK compatibility** — `content/api/anthropic-compatibility.mdx` (`/v1/messages`).
- **Modelfile** — `content/modelfile.mdx`: `FROM`, `PARAMETER` (valid parameters table), `TEMPLATE`, `SYSTEM`, `LICENSE`, `MESSAGE`, `CAPABILITY`, `REQUIRES`; template syntax in `template.mdx`.
- **Tool calling / structured outputs / thinking** — `content/capabilities/tool-calling.mdx`, `structured-outputs.mdx`, `thinking.mdx`.
- **Embeddings** — `content/capabilities/embeddings.mdx`, `POST /api/embed` in the spec.
- **Decision models (classify / yes-no / score)** — `content/capabilities/decision.mdx`, `POST /v1/systemone`, `ollama run <model> --ask`.
- **GPU support / pick a GPU** — `content/gpu.mdx` (`CUDA_VISIBLE_DEVICES`, `ROCR_VISIBLE_DEVICES`, `HSA_OVERRIDE_GFX_VERSION`, `GGML_VK_VISIBLE_DEVICES`, `OLLAMA_VULKAN`).
- **Logs and troubleshooting** — `content/troubleshooting.mdx` (`~/.ollama/logs/server.log`, `journalctl -u ollama`, `OLLAMA_DEBUG`, `OLLAMA_LLM_LIBRARY`).
- **Local-only mode** — `content/faq.mdx` "How do I disable Ollama's cloud features?" (`disable_ollama_cloud` in `~/.ollama/server.json`, or `OLLAMA_NO_CLOUD=1`).
- **Connect a coding tool** — `ollama launch` in `content/cli.mdx`, then `content/integrations/<tool>.mdx`.

## Version notes

- v0.40.0: on Apple Silicon, model architectures the MLX runtime supports now run on MLX by default; decision models and an embedding model are available on MLX.
- v0.40.14: OpenAI-compatible endpoints no longer override a model's packaged sampler defaults (no `temperature`/`top_p` sent means the model's own values, as with `/api/chat`).
- v0.40.16: `/v1/responses` respects `truncation` and no longer silently truncates by default; `/v1/models` returns an empty list instead of `null`.
- The decision guide says System One needs Ollama v0.35.0+ (Clef models v0.35.1+); the spec says cloud decision models need v0.40.5+.
- The API is not strictly versioned; upstream says deprecations are announced in release notes (`content/api/introduction.mdx`). The spec's own `info.version` is `0.1.0`, unrelated to the Ollama release number.
- Many v0.40.x patch notes concern `ollama launch` (Claude Code, Codex, OpenCode integration) and the OpenAI Responses / Anthropic Messages compatibility layers; read `content/release-notes/` for details.

## Search tips

- The default local server is `http://localhost:11434`; native endpoints live under `/api/` (`/api/chat`, `/api/generate`, `/api/embed`, `/api/tags` = list models, `/api/ps` = running models, `/api/show`, `/api/pull`, `/api/create`).
- "Keep alive" (`keep_alive` request field / `OLLAMA_KEEP_ALIVE`) controls how long a model stays loaded; the FAQ gives the default as 5 minutes.
- Models are referenced as `name:tag` (e.g. `gemma4:31b`); cloud models use a `:cloud` tag or the hosted API.
- "System One" is Ollama's name for decision models (Nimble, Tev1, Clef, Clef Flash).
- `ollama launch` configures third-party coding tools to use Ollama.
- Model options (`temperature`, `num_ctx`, `num_predict`, ...) are `options` in the API and `PARAMETER` in a Modelfile; search `ModelOptions` in `api/schemas.md`.
- Pages are MDX with Mintlify components such as `<Note>` and `<Tabs>`.
