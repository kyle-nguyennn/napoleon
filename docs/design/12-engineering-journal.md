# Engineering journal

Status: proposed.

Provide a live, persistent, human-readable Markdown journal of agent activity, explicit decision rationales, assumptions, alternatives, inter-role communication, tool actions/results, verification and human interventions. Capture provider-exposed reasoning/chain-of-thought fields only where explicitly available and permitted by the provider; label them by provenance and distinguish reasoning summaries from raw exposed traces. Never attempt to extract hidden reasoning, bypass provider restrictions, or fabricate missing traces. Reasoning capture is opt-in, redacted, access-controlled and subject to retention policy. Agents should emit concise decision summaries regardless of trace availability.

Use controller-owned append-only JSONL initially, with one serialized writer, monotonic sequence, durable flush and recovery of incomplete trailing records. Markdown is a derived projection, regenerated atomically and never authoritative. Migrate to SQLite transactional event/state storage in P6. Each event includes event_id, sequence, UTC timestamp, session_id, project_id, task_id, contract_revision, agent_id, role, persona, harness, model, event_type, recipient_id, correlation_id, causation_id and payload. Record source and availability of reasoning fields. Redact secrets before persistence, including raw stdout/stderr; do not log credentials. Restrict local files to the user; do not commit logs to managed repositories.

Runtime layout: ~/.napoleon/projects/<project>/sessions/<session>/{events.jsonl,journal.md,decisions.md,session.yaml,tasks/,artifacts/,agents/<agent>/{messages.jsonl,stdout.log,stderr.log}}. Raw streams are optional and subject to the same redaction and retention controls.

Proposed CLI: napo logs --follow; --agent ID; --type decision/message. Markdown can be viewed with Emacs auto-revert-mode. Journal updates as events arrive; adapters that only return final output must disclose that limitation.

Proposed modules: observability/{event,event_store,journal,renderer,redaction}.py. Reuse telemetry for cost and metrics rather than duplicating event ownership.

Acceptance: concurrent producers preserve event order and IDs; restart recovers persisted events; Markdown replay matches event history; secret fixtures are redacted; absent reasoning is explicitly marked unavailable; logs never grant permissions.

## Native event ingestion
Normalize native hooks/streams into global events with parent execution ID, native session/agent ID, source event ID, provenance and visibility (full/partial/unavailable). Deduplicate and preserve source timestamps; global sequence is ingestion order, not causal order. Record unavailable child events explicitly. Never infer private reasoning or claim complete coverage. Team-level results and evidence remain mandatory.
