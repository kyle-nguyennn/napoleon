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
