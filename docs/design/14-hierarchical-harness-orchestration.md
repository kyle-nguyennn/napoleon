# Hierarchical harness orchestration

Status: proposed; capability claims require P0 validation.

## Ownership
Napoleon owns global DAG, task contracts, cross-harness messages, resource reservations, independent QA, journal and human approval. Harness owns local agent loop, context, subagents, local messaging and tools. Reuse native worktrees only when ownership and cleanup can be verified.

## Adapter contract
Discover versioned capabilities: individual/team invocation, model selection, event streaming, child identities, messaging, cancellation, resume, isolation, quotas and usage. Each capability has supported/unsupported/unknown and evidence. Submit execution unit (single or team), role, contract revision, workspace, allowed tools, budget and deadline; return execution handle, normalized events, artifacts, usage and terminal status. Native session IDs are opaque. Never assume API features are available in CLI or subscription.

## Scheduling and safety
Reserve global resources for a team including bounded child concurrency where enforceable. If native fanout cannot be bounded, reject strict-budget team execution or fall back to single agent. Unknown usage is not zero. Avoid double counting parent/child usage. Independent QA runs outside implementation authority; protected tests and human merge approval remain mandatory. Cancellation and intervention are capability-aware; stale results cannot pass gates.

## Acceptance
Fake adapters exercise team and single execution, unknown capability fallback, nested event deduplication, budget rejection, cancellation and stale results. Real smoke tests document each installed harness. No native team capability is assumed until verified.
