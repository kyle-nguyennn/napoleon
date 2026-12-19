# Extensible providers and harnesses

Status: proposed.

Separate provider (inference endpoint/auth), model (capabilities and limits), harness (agent loop/tools), role/persona and execution instance. Users can register self-hosted Ollama, vLLM, llama.cpp or other OpenAI-compatible endpoints, hosted APIs, and custom harness plugins. Examples are integration targets, not verified compatibility. Native subscription harnesses retain their own authentication and model restrictions. A bare inference endpoint is not an autonomous harness: pair it with a compatible existing harness or explicitly registered agent-loop adapter. Never assume arbitrary models work with proprietary harnesses.

## Configuration example
```yaml
providers:
  local:
    type: openai_compatible
    base_url: http://127.0.0.1:8000/v1
    api_key_env: LOCAL_API_KEY
  external:
    type: openai_compatible
    base_url: https://example.invalid/v1
    api_key_env: EXTERNAL_API_KEY
models:
  local-coder:
    provider: local
    model_id: my-coding-model
    max_concurrency: 2
    cost_policy: unknown
harnesses:
  custom:
    adapter: my_plugin:Adapter
    models: [local-coder]
```
Schema is illustrative. Support explicit provider/model/harness registry, versioned adapter protocol and opt-in trusted Python entry points. No automatic execution of repository-supplied plugins. Credentials via environment/secret references; redact logs; validate endpoints and network permissions; never send secrets or proprietary context to unapproved providers. Local endpoints require explicit network policy; remote endpoints use TLS by default.

Probe tool calling, structured output, context limits, streaming, reasoning visibility, cancellation and native teams separately. Unknown capability cannot satisfy strict requirements. Track local GPU capacity, concurrency, latency and user-defined cost; self-hosted inference is not necessarily free. Route only compatible approved combinations; preserve independent QA and budget constraints. No mandatory hosted API or proprietary harness dependency.

Acceptance: register mock custom provider and harness without modifying core; test local compatible endpoint opt-in smoke, missing credentials, unsupported tool calling, plugin trust, redaction, endpoint policy, capability-aware routing and unknown cost.
