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

## Independent composition and tool-use bridge
Provider, model, harness, tool registry/protocol/executor, persona, role and global orchestration have separate versioned interfaces. Harness coordinates inference and tool execution; this is not a strict linear stack. Compatibility is validated rather than assumed. A text-only model may discover authorized tools via harness-provided catalog/search and emit structured textual action requests. Support native function calling, constrained structured output and validated text action envelopes as distinct capability modes. Harness parses and schema-validates requests, checks permissions and budgets, executes in sandbox, returns observations and repeats within bounded steps. Never execute arbitrary generated text as commands; malformed actions get bounded repair or fail closed. Tool results are untrusted data. Native harnesses may own this loop; implement a minimal reusable bridge only for models without compatible harness support. Test mock text-only model discovery, action selection, malformed requests, unauthorized tools, prompt injection in tool results, timeout and loop limits. Model ability to reliably select tools must be evaluated, not assumed.


## Programmatic execution mode (future)
Add Programmatic Tool Calling (PTC) as a separate probed capability rather than assuming it from native function calling. Distinguish provider-managed PTC, harness-native PTC and Napoleon's sandbox backend. Generated Python may only run in a verified isolated runtime with brokered RPC and scoped schema discovery; the prohibition on executing generated text in the trusted host remains. Keep structured action envelopes and native direct tool calling as fallbacks, without silently relaxing authorization or isolation. Compare compatible backends empirically on task success, inference usage, latency, cost, control and evidence. See [execution isolation and PTC](07-execution-isolation.md).
