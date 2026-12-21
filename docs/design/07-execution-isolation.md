# Execution Isolation

Status: proposed.

One worktree and branch per task. Worktrees are not security sandboxes: restrict filesystem, credentials and network separately. Never allow workers to push to protected branches.


## Programmatic Tool Calling (PTC)

Status: proposed post-V1 extension; no new dependency for P0–P8 or the V1 graduation demo. PTC composes capability invocations in model-generated Python rather than requiring inference at each call. MCP is a discovery/transport adapter, not a competing execution model. Retain native harness tool loops and simple direct tool calls. Prefer provider-native PTC when validated and compatible with policy, otherwise use Napoleon's provider-independent runner. A bare LLM need only generate code against a scoped SDK; actual syntax, capability selection and task success must be evaluated.

### Trust boundary and execution flow

```mermaid
flowchart TD
  subgraph Host["Trusted control plane"]
    O[Orchestrator and session identity]
    M[Sandbox manager]
    G[Capability gateway]
    R[Schema registry and policy]
    E[Event journal and budgets]
    O --> M
    O --> G
    R --> G
    G --> E
  end
  subgraph Guest["Untrusted ephemeral sandbox"]
    P[Generated Python program]
    S[Scoped SDK / RPC proxy]
    P --> S
  end
  M -->|code and bounded inputs| P
  S <-->|framed RPC requests and results| G
  G --> A[Approved MCP / native SDK / CLI / agent adapters]
  P -->|bounded final result| O
```

The trusted host owns session identity, credentials, authorization and external side effects. The guest gets code, scoped schemas, explicitly authorized data and a thin RPC SDK; never host credentials, Docker socket, broad host mounts or arbitrary outbound connectivity. Treat all guest messages, generated code and tool results as untrusted. SDK visibility is a convenience, never an authorization boundary. Validate method and parameters, resource scope, session identity, rate/concurrency limits and budget on every call. Session identity comes from the trusted transport binding, not guest-supplied claims. Reject unknown operations by default. Prevent access to privileged shell, unapproved repositories or production trading, including through indirect tool calls. Existing independent QA and human merge approval apply; gateway cannot grant itself broader authority.

### Runtime and transport choices

Own the execution contracts, SDK generation, registry, policy, journal and routing; reuse established sandbox technology instead of constructing a Python-language security boundary. Expose an interchangeable SandboxBackend interface (create, execute, terminate; explicit cancellation, limits and artifact handling). Start with a rootless, hardened Docker prototype for local trusted development; prefer gVisor or equivalent stronger isolation for model-generated/untrusted workloads after threat-model and compatibility testing. Evaluate Firecracker microVMs for multi-tenant deployment only when justified. Subprocesses are development-only, not isolation of untrusted code. A failed sandbox capability check fails closed, not a silent downgrade.

Initial transport: bounded framed JSON-RPC over dedicated pipes/attached streams (separate protocol from logs, no TTY, handle backpressure and cancellation). JSON-RPC is the invocation protocol; pipes, Unix sockets, VM vsock or authenticated remote transports are replaceable IPC mechanisms. Do not expose general host socket access. Firecracker vsock is an option for host/guest communication without general IP networking. Implement correlation IDs, strict schemas, frame/response limits and deadlines; handle partial frames, malformed messages and unexpected EOF. Gateway must assume a malicious guest can emit arbitrary RPC requests without using the SDK.

Container baseline: immutable pinned image, non-root user, no privileged mode or host devices, default-deny network, read-only root filesystem, bounded temporary space, dropped capabilities, no-new-privileges, seccomp/LSM controls as supported, CPU/memory/PID/wall-time/output limits. Enforce limits in the trusted host, kill the full execution environment on deadline and clean up resources; test actual enforcement on target platform. Avoid shared writable host worktrees; stage explicitly scoped files and validate returned artifacts before promotion. No claim of complete security from Docker flags, Python AST checks or restricted built-ins. Require threat modeling and adversarial testing before expanding exposure.

### Capability contracts and durable semantics

Version method schemas and SDK, discover authorized capabilities progressively and expose only relevant documentation. A single generated program can loop, filter, branch and perform bounded concurrency; return concise results instead of flooding model context. Preserve direct tool calls for workflows requiring model judgment every step. Record code hash, inputs/artifact references, runtime/image and schema versions, session/agent/unit identity, policy decisions, tool request/result metadata, errors, resource costs and final output; redact secrets and apply retention policy. Do not claim deterministic replay of external services: use recorded responses or pinned simulators, and separate replay from re-executing side effects.

Start read-only with mocked tools; mutations require an external approval policy and idempotency keys where supported. For uncertain external outcomes reconcile before retry; never assume exactly-once effects. Durable execution can pause at approval, resume via checkpoints or controlled replay without duplicating previously executed side effects; bind approvals to exact normalized operation and parameters. Cross-unit calls must respect delegated authority and escalation boundaries. Long-running tasks use bounded execution budgets; escalate uncertainty or missing capability to the manager.

### Acceptance criteria and roadmap linkage

- Mock model emits one Python program that composes multiple authorized mock calls and returns filtered output; no inference between these calls. Compare token, latency, cost and success with direct tool calling.
- Unauthorized methods/resources, spoofed identity, schema violations, malformed oversized requests, secrets access and network/filesystem escape attempts fail closed; enforce CPU, RAM, PID, time and output budgets and clean up after failure.
- Test request correlation, bounded concurrency, cancellation, timeout, broken transport, replay/redaction and separate logs. Verify no model-generated code path executes inside the trusted host.
- Later: approval/denial, checkpoint/restart, idempotency and reconciliation tests; independent QA for reusable workflow promotion.
- QuantPiece may consume the PTC SDK for research/backtests. Trading strategy workers have distinct execution policies and lifecycle; risk controls and approval stay outside the sandbox. No live trading from this proposal.

See [roadmap](../roadmap.md). References: [Anthropic PTC](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling), [Cloudflare Code Mode](https://blog.cloudflare.com/code-mode-mcp/), [gVisor security model](https://gvisor.dev/docs/architecture_guide/security/), [Firecracker vsock](https://github.com/firecracker-microvm/firecracker/blob/main/docs/vsock.md), [Docker rootless mode](https://docs.docker.com/engine/security/rootless/). These establish precedents, not proof that Napoleon's implementation is secure or compatible.
