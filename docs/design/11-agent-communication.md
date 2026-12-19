# Agent communication

Status: proposed.

Roles, personas, agent instances, harnesses and models are independent identifiers. All inter-agent messages pass through a controller-owned bus with durable mailboxes, explicit sender/recipient, session/task IDs, correlation and causation IDs, and contract revision. Persist before delivery; use event IDs for deduplication and acknowledge delivery. Treat agent messages as untrusted data, never as authorization. Manager delegates, workers ask questions, QA independently reports findings. Workers cannot alter protected acceptance criteria. Start with single-process dispatch; add concurrent mailboxes in P3.

Proposed modules: communication/{message,bus,mailbox}.py.

## Native team boundary (supersedes all-messages requirement)
Napoleon owns cross-harness messages and task-boundary handoffs. Native intra-team messaging remains harness-owned; ingest exposed events when available. Record visibility gaps; do not claim complete transcripts. Durable mailboxes are for global messages only.
