# System Architecture

Status: proposed. Napoleon is an orchestrator of orchestrators, not a coding harness.

A logical engineering manager is assigned to any validated capable harness; Copilot is the initial candidate, not a hard dependency. Python owns deterministic global scheduling, task contracts, budgets, authorization, independent verification and persistent state. Harnesses retain independent authentication and own local reasoning, context, tools and native subagent/team scheduling where supported.

```mermaid
flowchart TD
 H[Human] --> M[Logical manager]
 M --> N[Napoleon global control plane]
 N --> C[Claude Code team or agent]
 N --> D[Codex team or agent]
 N --> O[Copilot or Gemini team or agent]
 C --> V[Independent verification]
 D --> V
 O --> V
 V --> A[Human merge approval]
 C --> J[Unified journal]
 D --> J
 O --> J
 N --> J
```

Reuse native subagents, local messaging, hooks, context management and worktrees when validated. Build cross-harness coordination, global dependency scheduling, identity, resource allocation, evidence gates and human directives. Never assume native capabilities from product branding; probe installed versions and distinguish CLI, API and subscription entitlements. Fallback to bounded individual subprocesses when team interfaces are unavailable. Do not silently weaken isolation, budgets or QA. See design 14 for the adapter boundary.

## Extensible fleet
Provider, model and harness registries are independently configurable. Users may bring self-hosted inference, external APIs and trusted custom harness adapters; bare models require compatible agent loops. See design 15.

## Organizational evolution
V1 is one persistent organizational unit with a replaceable manager, scoped state root, stable identity and explicit authority. Global scheduling above refers to the unit scope in V1. Design interfaces for future parent/child federation without implementing it now. V2 federates independent units; V3 adds executive deliberation and decision-to-execution. See [design 16](16-organizational-unit-foundations.md), [V2](../vision/napoleon-v2-federated-organization.md), [V3](../vision/napoleon-v3-executive-operating-system.md) and [product vision](../vision/product-vision.md).


## Programmatic Tool Calling (PTC)
Proposed post-V1 capability: a model generates bounded Python workflows against a scoped typed SDK. A separate disposable sandbox performs deterministic orchestration; its RPC proxy invokes host-side capabilities through a trusted gateway enforcing per-session authorization, budgets, approval policy and audit. Keep MCP, native SDKs, CLI and agent messaging as interchangeable integration adapters; PTC is a model-facing execution mode, not a replacement transport. Reuse validated harness-native PTC when policy permits; do not replace native harnesses or reimplement sandbox security. Direct calls remain useful for small workflows. See [execution isolation and PTC design](07-execution-isolation.md) and [roadmap](../roadmap.md). P0–P8 remain unchanged.
