<div align="center">

<p>
  <img src="assets/banner.svg" alt="IITE — Infinite Intelligence Token Engine banner" width="100%">
</p>

<h1>
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/infinite-intelligence-token-engine-wordmark-light.svg">
    <img src="assets/infinite-intelligence-token-engine-wordmark-dark.svg" alt="Infinite Intelligence Token Engine" width="760">
  </picture>
</h1>

<p><strong>Stop thinking about token providers. Intelligence that simply works in the background.</strong></p>

<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>
[![License: MIT](https://img.shields.io/badge/License-MIT-2e7d32.svg?style=for-the-badge)](https://github.com/ishandutta2007/IITE/blob/main/LICENSE)
[![Python 3.14](https://img.shields.io/badge/python-3.14-3776ab.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Package Manager: uv](assets/package-manager-uv.svg)](https://github.com/astral-sh/uv)
[![Testing: Pytest](https://img.shields.io/badge/Testing-Pytest-ad1457.svg?style=for-the-badge)](https://github.com/pytest-dev/pytest)
[![Type Checker: Pyrefly](https://img.shields.io/badge/Type%20Checker-pyrefly-fdd835.svg?style=for-the-badge)](https://github.com/pyrefly-org/pyrefly)
[![Formatter: Ruff](https://img.shields.io/badge/Formatter-ruff-bf4b00.svg?style=for-the-badge)](https://github.com/astral-sh/ruff)
[![Logging: Loguru](https://img.shields.io/badge/logging-loguru-00695c.svg?style=for-the-badge)](https://github.com/Delgan/loguru)
[Philosophy](#why-infinite-intelligence-token-engine) · [Quick Start](#quick-start) · [Background Routing](#background-resilience--routing) · [Token Sources](#supported-token-sources) · [Integrations](#integrations) · [API](#universal-local-api) · [Mobile](#mobile--voice-control) · [Roadmap](#planned-features) · [Lifecycle](#lifecycle--diagnostics)
<a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>

</div>

<p align="center">
  <em>Infinite-Intelligence-Token-Engine (IITE) is an independent open-source project. Not affiliated with or endorsed by Anthropic, OpenAI, Google, or any upstream model vendor.</em>
</p>

---

## Why Infinite Intelligence Token Engine?

Most AI coding setups force you to become a token-supply administrator. You pick a single vendor, hardcode one API key into three different editors, hit a rate limit mid-refactor, get interrupted by a transient outage, and rewrite configs every time a better or cheaper model ships.

**IITE rejects that coupling.**

Its core ideology is simple: **you should never have to worry about the token provider at all.** Tokens are an infrastructure detail—like electricity behind a wall outlet or packets behind a network socket. Your job is to ship software; **IITE** runs quietly in the background and makes sure intelligence is always on tap.

### What That Means in Practice

- **Zero Provider Anxiety:** Connect your coding agents, desktop apps, IDEs, and scripts to one permanent local endpoint (`127.0.0.1:8082`). Change upstream providers, rotate keys, or blend cloud, OAuth subscription, and local GPU models without touching any client configuration.
- **Invisible Background Daemon:** Launch any harness with `iite-*` or start the tray/menu-bar app once. IITE boots silently in the background, manages state in `~/.iite/`, discovers local runtimes automatically, and stays out of your way.
- **Self-Healing Continuity:** Upstream 429s, provider outages, and quota exhaustion are absorbed before your agent ever sees an error—via automatic retries, configurable rate-limit & concurrency shaping, ordered multi-key rotation, and seamless cross-provider fallback chains.
- **Write Once, Speak Every Protocol:** Every client uses its own native protocol—Anthropic Messages (`/v1/messages`), OpenAI Chat Completions (`/v1/chat/completions`), OpenAI Responses (`/v1/responses`), or Gemini (`generateContent`)—while IITE translates streaming, tool use, vision, and interleaved thinking transparently behind the scenes.
- **Silent Token Efficiency:** Optional [RTK](https://github.com/rtk-ai/rtk) and [Headroom](https://github.com/headroomlabs-ai/headroom) integration cuts token consumption by up to 90% automatically, stretching every quota further without changing how you work.

<div align="center">
  <img src="assets/how-it-works.svg" alt="Infinite Intelligence Token Engine background routing architecture" width="760">
</div>

---

## One Engine, Every Surface

Point any coding harness, editor, desktop app, or mobile chat at IITE once—then stop thinking about what powers it underneath.

| Surface | Supported Clients & Endpoints |
| --- | --- |
| **Terminal Harnesses** | [Claude Code](https://code.claude.com/docs/en/overview) (`iite-claude`), [Codex](https://github.com/openai/codex) (`iite-codex`), [Pi](https://github.com/earendil-works/pi) (`iite-pi`), [OpenCode](https://github.com/anomalyco/opencode) (`iite-opencode`), [Cline](https://github.com/cline/cline) (`iite-cline`), [Hermes](https://github.com/NousResearch/hermes-agent) (`iite-hermes`), [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) (`iite-dsh`), [Grok Build](https://github.com/xai-org/grok-build) (`iite-grok`), [Muse Code](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2/) (`iite-muse`), [Aider](https://aider.chat/) (`iite-aider`), [Antigravity CLI](https://antigravity.google/docs/getting-started/) (`iite-agy`) |
| **Desktop & IDEs** | [VS Code Chat](https://code.visualstudio.com/), Claude Code for VS Code, [Codex App](https://learn.chatgpt.com/docs/app) & extension, [Claude Desktop](https://claude.ai/download), DeepSeek Harness Desktop, [JetBrains ACP](https://www.jetbrains.com/) |
| **Browser Workspace** | Built-in native Code sessions with live model routing and repository exploration |
| **Remote & Voice** | [Discord](https://discord.com/) and [Telegram](https://telegram.org/) bots with voice notes via [NVIDIA NIM](https://docs.nvidia.com/nim/speech/latest/asr/deploy-asr-models/whisper.html) or local [Whisper](https://github.com/openai/whisper) |
| **Direct APIs** | `/v1/messages` (Anthropic), `/v1/chat/completions` (OpenAI), `/v1/responses` (OpenAI Responses), `/v1/models/{model}:generateContent` (Gemini) |

<div align="center">
  <img src="assets/browser-code-session.png" alt="Native browser Code session in Infinite Intelligence Token Engine" width="760">
  <p><em>Native browser Code sessions managed directly by the IITE background engine.</em></p>
</div>

---

## Quick Start

Set up the engine once. After that, launch your tools and forget the plumbing exists.

<a id="install"></a>

### 1. Install the Engine

**macOS / Linux:**

```bash
curl -fsSL "https://raw.githubusercontent.com/ishandutta2007/IITE/main/scripts/install.sh" | sh
```

**Windows PowerShell:**

```powershell
& ([scriptblock]::Create((irm "https://raw.githubusercontent.com/ishandutta2007/IITE/main/scripts/install.ps1")))
```

During setup, select the coding agents you use and optionally enable [RTK](https://github.com/rtk-ai/rtk) + [Headroom](https://github.com/headroomlabs-ai/headroom) for automatic background token compression.

### 2. Start in the Background

- **Windows:** Open **Infinite Intelligence Token Engine** from the Desktop or Start Menu (lives in the system tray).
- **macOS:** Open **Infinite Intelligence Token Engine** from Applications or Desktop (lives in the menu bar).
- **Linux:** Run `iite-server` (or let any `iite-*` launcher auto-start it for you).

IITE opens its local Admin control plane automatically on first launch. To require a bearer token on the local proxy, enable **Proxy Authentication** in Admin.

<div align="center">
  <img src="assets/admin-page.png" alt="Infinite Intelligence Token Engine Admin Control Plane" width="760">
</div>

### 3. Attach Token Sources Once, Then Forget Them

Open **Providers** in the Admin UI and attach whatever capacity you have available—a free inference tier, an OAuth subscription (ChatGPT / GitHub Copilot), a cloud API key, or a local server (`Ollama`, `LM Studio`, `llama.cpp` are auto-discovered on startup).

For example, with NVIDIA NIM:
1. Generate a key at [build.nvidia.com/settings/api-keys](https://build.nvidia.com/settings/api-keys).
2. In **Admin UI → Providers → NVIDIA NIM**, click **Add key**, paste it, and **Save**.
3. Keep the default `MODEL` or pick any model from the dropdown, add optional **Fallback Models**, and click **Apply**.

> [!TIP]
> Add multiple keys per provider (drag to set priority) and stack multiple providers in **Fallback Models**. Once saved, IITE silently fails over across keys and providers whenever one throttles or goes down.

### 4. Launch Any Agent Normally

Every launcher ensures the background engine is alive and wires the agent automatically:

```bash
iite-claude      # Claude Code
iite-codex       # Codex CLI
iite-pi          # Pi Coding Agent
iite-opencode    # OpenCode
iite-cline       # Cline
iite-hermes      # Hermes Agent
iite-dsh         # DeepSeek Harness
iite-grok        # Grok Build
iite-muse        # Muse Code
iite-aider       # Aider
iite-agy         # Antigravity CLI
```

---

## Background Resilience & Routing

IITE centralizes routing, failover, and reasoning control in one place so individual agents never have to care about upstream quirks:

- **Automatic Failover & Multi-Key Pools:** Under **Admin UI → Model Config**, define an ordered **Fallback Models** list across any mix of providers and numbered API keys (`Key 1`, `Key 2`, …). When an upstream request fails or hits limits, IITE advances through your pool automatically. *(Note: a failed attempt may consume quota on more than one backend before a subsequent fallback succeeds.)*
- **Tier-to-Model Abstraction:** Set a global default `MODEL`, and optionally override Claude Code tiers (`MODEL_FABLE`, `MODEL_OPUS`, `MODEL_SONNET`, `MODEL_HAIKU`) so lightweight tasks route to fast backends while deep reasoning routes to frontier models—transparently.
- **Unified Reasoning Effort Control:** Per-model and per-fallback effort settings (**From client**, **Off**, **Low**, **Medium**, **High**, **X-High**, **Max**, or **Inherit**) let IITE normalize thinking budgets and effort flags into whatever encoding the active upstream provider expects.
- **Automatic Local Model Discovery:** Running **Ollama** (`http://localhost:11434`), **LM Studio** (`http://localhost:1234/v1`), or **llama.cpp** (`http://localhost:8080/v1`)? IITE probes and registers their loaded models automatically on startup (or on **Refresh models** / **Test**).
- **Custom Endpoints:** Add any OpenAI- or Anthropic-compatible endpoint under **Providers → Custom providers → Add provider** with automatic or explicit model IDs.

---

<a id="choose-a-provider"></a>
## Supported Token Sources

IITE supports **61+ upstream backends**—free tiers, pay-as-you-go APIs, personal subscriptions, inference routers, and local runtimes—all unified behind one interface. Availability and free-tier quotas are governed by each upstream provider.

<details>
<summary><strong>Complete Token Source Catalog (61+ Providers)</strong></summary>

| Provider | Admin UI Setting | Example `MODEL` |
| --- | --- | --- |
| [NVIDIA NIM](https://build.nvidia.com/settings/api-keys) | `NVIDIA_NIM_API_KEY` | `nvidia_nim/nvidia/nemotron-3-ultra-550b-a55b` |
| [OpenRouter](https://openrouter.ai/keys) | `OPENROUTER_API_KEY` | `open_router/openrouter/free` |
| [Groq](https://console.groq.com/keys) | `GROQ_API_KEY` | `groq/llama-3.3-70b-versatile` |
| [ClinePass](https://docs.cline.bot/getting-started/clinepass) | `CLINE_API_KEY` | `cline_pass/cline-pass/kimi-k3` |
| [OpenAI / ChatGPT](https://learn.chatgpt.com/docs/auth) | OAuth Connect in Admin UI | `openai/<model-id>` |
| [OpenAI API](https://platform.openai.com/api-keys) | `OPENAI_API_KEY` | `openai_api/gpt-5.6-sol` |
| [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-sdk/auth/authenticate) | OAuth Connect in Admin UI | `github_copilot/<model-id>` |
| [xAI (Grok)](https://console.x.ai/team/default/api-keys) | `XAI_API_KEY` | `xai/grok-4.5` |
| [Alibaba Cloud](https://www.alibabacloud.com/help/en/model-studio/get-api-key) | `ALIBABA_CLOUD_API_KEY` | `alibaba_cloud/<model-id>` |
| [QwenCloud Token Plan](https://home.qwencloud.com/api-keys) | `QWENCLOUD_API_KEY` | `qwencloud/qwen3.7-plus` |
| [QwenCloud Coding Plan](https://home.qwencloud.com/api-keys) | `QWENCLOUD_CODING_API_KEY` | `qwencloud_coding/qwen3.7-plus` |
| [Together AI](https://api.together.ai/settings/api-keys) | `TOGETHER_API_KEY` | `together/zai-org/GLM-5.2` |
| [DeepInfra](https://deepinfra.com/dash/api_keys) | `DEEPINFRA_API_KEY` | `deepinfra/deepseek-ai/DeepSeek-V4-Flash` |
| [SiliconFlow](https://cloud.siliconflow.com/account/ak) | `SILICONFLOW_API_KEY` | `siliconflow/Qwen/Qwen3-32B` |
| [Nebius Token Factory](https://tokenfactory.nebius.com/project/api-keys) | `NEBIUS_API_KEY` | `nebius/Qwen/Qwen3-30B-A3B` |
| [Chutes](https://chutes.ai/docs/getting-started/authentication) | `CHUTES_API_KEY` | `chutes/Qwen/Qwen3-32B-TEE` |
| [Featherless AI](https://featherless.ai/account/api-keys) | `FEATHERLESS_API_KEY` | `featherless/Qwen/Qwen3-32B` |
| [Agnes AI](https://agnes-ai.com/) | `AGNES_API_KEY` | `agnes/agnes-2.0-flash` |
| [ZenMux](https://zenmux.ai/platform/pay-as-you-go) | `ZENMUX_API_KEY` | `zenmux/deepseek/deepseek-v4-flash-free` |
| [W&B Inference](https://wandb.ai/settings) | `WANDB_API_KEY` | `wandb/openai/gpt-oss-20b` |
| [Anthropic](https://platform.claude.com/settings/keys) | `ANTHROPIC_API_KEY` | `anthropic/<model-id>` |
| [Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt) | `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_BASE_URL` | `azure_openai/<deployment-name>` |
| [Google AI Studio (Gemini)](https://aistudio.google.com/apikey) | `GEMINI_API_KEY` | `gemini/models/gemini-3.1-flash-lite` |
| [Google Vertex AI](https://cloud.google.com/vertex-ai/generative-ai/docs/start/openai) | `VERTEX_PROJECT_ID` + ADC | `vertex/google/gemini-3.5-flash` |
| [DeepSeek](https://platform.deepseek.com/api_keys) | `DEEPSEEK_API_KEY` | `deepseek/deepseek-chat` |
| [Mistral La Plateforme](https://console.mistral.ai/) | `MISTRAL_API_KEY` | `mistral/devstral-small-latest` |
| [Mistral Codestral](https://console.mistral.ai/) | `CODESTRAL_API_KEY` | `mistral_codestral/codestral-latest` |
| [OpenCode Zen](https://opencode.ai/auth) | `OPENCODE_API_KEY` | `opencode_zen/gpt-5.3-codex` |
| [OpenCode Go](https://opencode.ai/auth) | `OPENCODE_API_KEY` | `opencode_go/minimax-m2.7` |
| [Vercel AI Gateway](https://vercel.com/docs/ai-gateway/models-and-providers) | `AI_GATEWAY_API_KEY` | `vercel/openai/gpt-5.5` |
| [Amazon Bedrock](https://console.aws.amazon.com/bedrock/) | `AWS_BEARER_TOKEN_BEDROCK` | `bedrock/openai.gpt-oss-120b` |
| [Hugging Face Inference Providers](https://huggingface.co/settings/tokens) | `HUGGINGFACE_API_KEY` | `huggingface/Qwen/Qwen3-Coder-480B-A35B-Instruct:fastest` |
| [Cohere](https://dashboard.cohere.com/api-keys) | `COHERE_API_KEY` | `cohere/command-a-plus-05-2026` |
| [Wafer](https://wafer.ai/) | `WAFER_API_KEY` | `wafer/DeepSeek-V4-Pro` |
| [Kimi API](https://platform.moonshot.ai/console/api-keys) | `KIMI_API_KEY` | `kimi/kimi-k2.5` |
| [Kimi Code](https://www.kimi.com/code/console) | `KIMI_CODE_API_KEY` | `kimi_code/k3` |
| [MiniMax](https://platform.minimax.io/user-center/basic-information/interface-key) | `MINIMAX_API_KEY` | `minimax/MiniMax-M3` |
| [Cerebras Inference](https://cloud.cerebras.ai/) | `CEREBRAS_API_KEY` | `cerebras/gpt-oss-120b` |
| [SambaNova](https://cloud.sambanova.ai/apis) | `SAMBANOVA_API_KEY` | `sambanova/Meta-Llama-3.3-70B-Instruct` |
| [Kilo.ai](https://kilo.ai) | `KILO_API_KEY` | `kilo/kilo-auto/free` |
| [Fireworks AI](https://fireworks.ai/account/api-keys) | `FIREWORKS_API_KEY` | `fireworks/accounts/fireworks/models/llama-v3p3-70b-instruct` |
| [Novita AI](https://novita.ai/settings/key-management) | `NOVITA_API_KEY` | `novita/deepseek/deepseek-v4-flash-0731` |
| [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/) | `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID` | `cloudflare/@cf/moonshotai/kimi-k2.6` |
| [Z.ai Coding Plan](https://z.ai/manage-apikey/apikey-list) | `ZAI_API_KEY` | `zai/glm-5.2` |
| [Z.ai API](https://z.ai/manage-apikey/apikey-list) | `ZAI_API_KEY` | `zai_api/glm-4.7-flash` |
| [TokenRouter](https://www.tokenrouter.com/) | `TOKENROUTER_API_KEY` | `tokenrouter/moonshotai/kimi-k3-free` |
| [NaraRoute](https://router.bynara.id/) | `NARAROUTE_API_KEY` | `nararoute/kimi-k3-free` |
| [Poolside AI](https://platform.poolside.ai/) | `POOLSIDE_API_KEY` | `poolside/poolside/laguna-s-2.1` |
| [LLM7.io](https://dash.llm7.io/) | `LLM7_API_KEY` | `llm7/default` |
| [Scaleway](https://console.scaleway.com/iam/api-keys) | `SCW_SECRET_KEY` | `scaleway/deepseek/deepseek-v4-flash` |
| [Lightning AI](https://lightning.ai/) | `LIGHTNING_API_KEY` | `lightning/lightning-ai/Qwen3.8-27B` |
| [Experiential Labs](https://platform.experientiallabs.ai/) | `EXPLABS_API_KEY` | `experiential/union-alpha` |
| [Cheaper Inference](https://cheaperinference.com/signup) | `CHEAPER_INFERENCE_API_KEY` | `cheaperinference/gpt-5.4-mini` |
| [OrcaRouter](https://www.orcarouter.ai/) | `ORCAROUTER_API_KEY` | `orcarouter/deepseek/deepseek-v4-flash-free` |
| [Atlas Cloud](https://console.atlascloud.ai/api-keys) | `ATLASCLOUD_API_KEY` | `atlascloud/deepseek-ai/deepseek-v4-flash` |
| [xKiro](https://xkiro.com/) | `XKIRO_API_KEY` | `xkiro/qwen/qwen3.7-flash:free` |
| [Opper](https://platform.opper.ai/) | `OPPER_API_KEY` | `opper/claude-sonnet-4-6` |
| [Ollama Cloud](https://ollama.com/settings/keys) | `OLLAMA_API_KEY` | `ollama_cloud/qwen3-coder:480b` |
| [LM Studio](https://lmstudio.ai/) | `LM_STUDIO_BASE_URL` | `lmstudio/<model-id>` |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | `LLAMACPP_BASE_URL` | `llamacpp/<model-id>` |
| [Ollama](https://ollama.com/) | `OLLAMA_BASE_URL` | `ollama/<model-tag>` |

</details>

<details>
<summary><strong>Provider-specific notes</strong></summary>

- **OAuth Subscriptions (ChatGPT & GitHub Copilot):** Connect via **Providers → OAuth providers** in Admin (Copilot requires [Copilot CLI 1.0.83](https://github.com/github/copilot-cli/releases/tag/v1.0.83) on `PATH`). Restart already-running agents after connecting.
- **Vertex AI:** Uses Google Application Default Credentials (`gcloud auth application-default login`) plus `VERTEX_PROJECT_ID` (and optional `VERTEX_LOCATION`, default `global`).
- **Azure OpenAI:** Set `AZURE_OPENAI_BASE_URL` to your full v1 endpoint (`https://YOUR-RESOURCE-NAME.openai.azure.com/openai/v1/`) and select a Chat Completions deployment.
- **Region / Plan Splits:** Alibaba Cloud defaults to Singapore (`ALIBABA_CLOUD_BASE_URL` for other regions). QwenCloud separates `qwencloud_coding/` and `qwencloud/`. Kimi separates `kimi_code/` and `kimi/`. OpenCode shares `OPENCODE_API_KEY` across `opencode_zen/` and `opencode_go/`.
- **Tool Support:** For coding agents, prefer tool-capable models with sufficient context length for system prompts and tool schemas.

</details>

---

<a id="connect-your-client"></a>
## Integrations

Run IITE on the same machine and user environment as your editor or desktop app, open **Admin UI → Integrations**, and click **Connect**:

- **VS Code Chat** & **Claude Code in VS Code** (plus standalone **Claude Code onboarding**)
- **Codex in VS Code and Codex App**
- **Claude Desktop** *(fully quit before connecting/disconnecting; Disconnect restores normal sign-in)*
- **DeepSeek Harness Desktop** *(open once before connecting)*
- **Claude Code in JetBrains ACP** *(install Claude Agent in JetBrains AI Assistant, start it once, connect in IITE, and select **IITE**)*

Reload or restart the client whenever Admin reports updated settings.

---

<a id="use-the-api-directly"></a>
## Universal Local API

Any SDK or script can treat `http://127.0.0.1:8082` as its sole model endpoint (`http://127.0.0.1:8082/v1` for OpenAI clients). Every configured model works across every API surface:

```bash
# Discover available models
curl "http://127.0.0.1:8082/v1/models?view=messages"
```

- **Anthropic Messages** (`POST /v1/messages`)
- **OpenAI Chat Completions** (`POST /v1/chat/completions`)
- **OpenAI Responses** (`POST /v1/responses`, always streamed)
- **Gemini** (`POST /v1/models/{model}:generateContent` or `:streamGenerateContent?alt=sse`)

```bash
curl http://127.0.0.1:8082/v1/messages \
  -H "Content-Type: application/json" \
  -d '{
    "model": "nvidia_nim/nvidia/nemotron-3-ultra-550b-a55b",
    "max_tokens": 1024,
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

If **Proxy Authentication** is enabled in Admin, pass your token as the client's API key or via `-H "Authorization: Bearer <token>"`.

---

<a id="use-from-your-phone"></a>
## Mobile & Voice Control

Run coding sessions remotely from **Discord** or **Telegram** via **Admin UI → Messaging**:

| Command | Behavior |
| --- | --- |
| `/stats` | Show active session state |
| `/stop` (standalone / reply) | Cancel all work, or cancel only the replied-to request |
| `/clear` (standalone / reply) | Clear all IITE conversations in this chat, or delete one reply chain |

Voice notes are supported out of the box using `nvidia_nim` transcription, or locally via Whisper (`--voice-local` on macOS/Linux, `-VoiceLocal` on Windows, with optional `--torch-backend cu130` / `-TorchBackend cu130`).

---

## Lifecycle & Diagnostics

```bash
iite-server --version   # Print installed version
iite-update             # Update to the latest IITE release (stop running commands first)
iite-doctor             # Generate and copy a diagnostic report for bug reports
```

<details>
<summary><strong>Uninstall &amp; standalone Muse Code helpers</strong></summary>

Stop all IITE commands and quit connected apps before uninstalling. Uninstalling removes Infinite Intelligence Token Engine, its desktop launchers, and `~/.iite/`, while keeping `uv`, Python, your coding agents, RTK, and Headroom.

**macOS / Linux:**

```bash
curl -fsSL "https://raw.githubusercontent.com/ishandutta2007/IITE/main/scripts/uninstall.sh" | sh
```

**Windows PowerShell:**

```powershell
& ([scriptblock]::Create((irm "https://raw.githubusercontent.com/ishandutta2007/IITE/main/scripts/uninstall.ps1")))
```

Standalone native-Windows Muse Code management:

```powershell
# Install or update Muse Code
& ([scriptblock]::Create((irm "https://raw.githubusercontent.com/ishandutta2007/IITE/main/scripts/install-muse.ps1")))

# Uninstall only the IITE-managed Muse Code copy
& ([scriptblock]::Create((irm "https://raw.githubusercontent.com/ishandutta2007/IITE/main/scripts/uninstall-muse.ps1")))
```

</details>

---

<a id="planned-features"></a>
## Planned Features

> [!NOTE]
> Today, IITE eliminates client-side rewrites and handles multi-key pools, manual fallback chains, local runtime discovery, protocol translation, and token compression. The roadmap below captures the upcoming capabilities designed to fulfill the **complete zero-worry background intelligence ideology**—removing manual provider curation, reactive failovers, and quota micromanagement altogether.

- **Intent-Driven Autopilot Routing (`iite/auto`)**
  Stop choosing explicit `provider/model-id` strings or hand-curating static fallback lists. IITE will classify each incoming turn by workload (quick edit, deep architectural reasoning, vision, long-context synthesis, or background compaction) and dispatch automatically according to a high-level posture (`free-first`, `balanced`, `max-quality`, or `local-only`).

- **Proactive Provider Health & Predictive Quota Orchestration**
  Move beyond reactive retries by scoring every key and backend continuously on time-to-first-token (TTFT), tool-call reliability, and rolling rate-limit / `Retry-After` reset windows. Degraded or cooling-down sources are sidelined via adaptive circuit breakers *before* an agent turn ever experiences a `429` stall.

- **Hedged Requests & Mid-Stream Checkpoint Recovery**
  Automatically launch a hedged backup request if an upstream stalls silently past a latency threshold, and deterministically repair/replay interrupted streams mid-tool-call onto the next healthy token source without corrupting active conversation state.

- **Budget Guardrails & Smart Quota Conservation**
  Define soft/hard daily and monthly spend caps per source or globally. Routine, high-volume sub-tasks (thread titles, context compaction, test-output summarization) automatically drain free tiers, subscriptions, or local GPUs first, preserving paid frontier capacity for complex reasoning steps.

- **Multi-Agent Token & Concurrency Scheduler**
  Coordinate shared upstream quotas across parallel terminal harnesses, IDE sessions, subagent swarms, and Discord/Telegram bots—preventing heavy background jobs from throttling your foreground interactive coding session.

- **Zero-Touch Credential Discovery & OS Keychain Vault**
  Opt-in setup wizard to discover existing developer environment keys automatically and store all credentials inside OS-native secret vaults (**macOS Keychain**, **Windows Credential Manager**, Linux **Secret Service**) instead of plaintext `.env` storage.

- **Semantic Response Cache & Cross-Backend Prefix Awareness**
  Local response caching for deterministic repeated sub-queries alongside capability-aware prompt caching hints, preserving cache efficiency and low latency even as traffic shifts across upstream vendors.

- **Token Economics & Reliability Telemetry**
  A unified Admin ledger surfacing failover saves, provider uptime, effective throughput, and total estimated spend avoided across free pools, local inference, RTK, and Headroom—keeping billing insight centralized while workflows remain vendor-blind.

- **Always-On Native OS Service & Trusted LAN GPU Mesh**
  First-class headless background service management (`launchd`, `systemd`, Windows Service) plus optional encrypted peer discovery so laptops can seamlessly borrow idle local GPU (`Ollama` / `LM Studio` / `llama.cpp`) capacity from a workstation on the same network.

---

## Project & License

- [Issues & Feature Requests](https://github.com/ishandutta2007/IITE/issues)
- [Contributing Guide](CONTRIBUTING.md)
- [Maintainers](MAINTAINERS.md)
- Licensed under the **MIT License** — see [LICENSE](LICENSE).
