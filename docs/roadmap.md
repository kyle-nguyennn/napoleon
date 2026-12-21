# Roadmap

P0 (#3): validate CLI authentication, noninteractive flags, native subagents/teams, hooks, events, cancellation, isolation and quota visibility.
P1 (#10): delegate one sandbox task using Copilot/Codex candidates; persistent JSONL and live Markdown journal with permitted exposed reasoning and provenance.
P2 (#15): capability-aware adapters for individual agents and native teams; cross-harness communication.
P3 (#20): global DAG scheduling, worktree ownership, concurrency budgets and cross-harness mailboxes; reuse local scheduling.
P4 (#25): MCP, portable manager role and authenticated human intervention with versioned contracts.
P5 (#31): independent QA, GitHub integration and decision audit trail; QuantPiece pilot.
P6 (#35): SQLite, recovery and event replay across native sessions.
P7 (#38): remote monitoring and control.
P8 (#43): empirical routing and escalation across individual agents and native teams.

Master tracker #44. See design 14 for reuse boundaries. All phases pending; scaffold only. Native team support is conditional on P0 evidence, not a prerequisite for the first single-agent demo.

Extension: P0 probes custom endpoints; P2 delivers configurable provider/model/harness registry and trusted plugin interface; P8 routes across approved hosted and self-hosted capacity. See design 15 and extension tickets.

## Future generations and V1 compatibility
Keep P0–P8 as the V1 delivery scope. P1 contracts/events carry stable unit identity; P2 manager identity independent of harness; P6 configurable isolated state roots and migration; P8 budget interfaces scoped to unit. See design 16. Future V2 federation and V3 executive war room are separately scoped in docs/vision; no future phase is a prerequisite for the current demo. Commercialization is an exploratory hypothesis, not a pivot from QuantPiece.

## V1 graduation (#50)
After release readiness, use a pinned V1 runtime to manage a bounded improvement to Napoleon itself, with independent QA, isolated worktree, human merge approval, rollback and actual evidence. Demonstrate separate Napoleon and QuantPiece state roots and manager replacement. Produce V2 handoff from observed limitations. V2/V3 remain future scope; no live self-modification.


## Post-V1 extension: Programmatic Tool Calling (PTC)
Proposed, not yet ticketed or committed delivery scope. Keep V1 P0–P8 and graduation #50 unchanged; existing native harness tools and MCP remain supported. See [engineering design](design/07-execution-isolation.md).

| Phase | Deliverable | Dependencies and exit evidence |
|---|---|---|
| V1 compatibility only | Preserve capability/adapter, scoped identity, audit and policy boundaries already planned; no mandatory PTC implementation | P0–P8; unchanged demo acceptance |
| V2 early — PTC pilot | Typed capability catalog, Python SDK proxy, versioned bounded RPC, interchangeable sandbox backend and host-side permission/budget gateway; local hardened Docker prototype and stronger isolation evaluation | V1 graduation; threat model; authorized read-only mock workflow with multiple calls in one generated program; denial, quotas, cancellation, redaction, cleanup and isolation tests |
| V2 — Durable PTC | Approval pause/resume, checkpoints, idempotency, reconciliation, reproducible recorded-response replay, per-unit capability scopes; native SDK/MCP adapters and harness-native PTC compatibility | Pilot evidence and unit policy contracts; restart without duplicate effects; cross-unit escalation tests; independent QA |
| V3 — Organizational workflow learning | Store versioned generated workflows, validate using independent tests, track reliability/cost, promote approved workflows into reusable departmental capabilities; evaluate remote execution and microVMs if needed | Durable PTC, workflow governance and evidence gates; no autonomous policy broadening or unapproved self-modification |

Benchmark PTC against direct/native tool loops on representative Napoleon workflows and optional QuantPiece research/backtest workloads: task correctness, model calls and tokens, latency, cost, security and human approval overhead. Adopt selectively based on measured outcomes, not an assumption that MCP is obsolete. QuantPiece remains independent and is a potential internal consumer; strategy execution requires its own policy and risk controls.
