# Organizational unit foundations

Status: proposed V1 compatibility requirements; V2/V3 implementation deferred.

Napoleon's durable identity is an organizational unit, not a model, process or chat session. A V1 instance manages one unit (initially engineering), with a stable unit ID, charter, logical manager identity, objectives, authority policy, resource budget and owned persistence. Replacing the manager model/harness must preserve institutional state. A unit may eventually have a parent and subordinate units; V1 does not implement distributed federation or recursive scheduling.

## Boundaries and persistence
Use configurable state roots, not a hardcoded global database. Each unit owns its database, journals, knowledge, decisions, artifacts and session folders. Store schema version and stable organization/unit IDs in manifests, task contracts, events and artifact references. Existing single-project installations migrate to a default unit without losing history. Keep secrets in secret references, not shared knowledge. Separate managed Git worktrees from operational state. Scope all reads/writes by unit and authenticated authority; filesystem paths alone are not security isolation.

## Interfaces
Define versioned unit identity, status/briefing, message envelope, resource budget and decision/commitment contracts. Include sender, recipient, correlation ID, revision, provenance, timestamp and idempotency key. V1 may implement these locally; do not require network services. Avoid direct cross-unit database access. Authority is externally enforced, not inferred from persona or message text. Shared resource reservations must eventually be coordinated by a parent control plane.

## V1 compatibility acceptance
Two independent local instance configurations can use separate state roots without collisions; manager replacement preserves identity and history; scoped messages and artifacts carry unit IDs; unauthorized cross-unit access is denied; schema migration preserves existing records. Preserve independent QA and human merge approval. No V2/V3 feature is required for the QuantPiece demo.

See [V2](../vision/napoleon-v2-federated-organization.md) and [V3](../vision/napoleon-v3-executive-operating-system.md).

## Future recursive escalation and external collaboration
Preserve parent goal IDs, versioned constraints, evidence references, feasibility status and escalation provenance in extensible contracts. V2 adds recursive goal decomposition and upward capability/risk assessment; V3 adds external advisory councils with human-approved participation and disclosure. V1 does not require distributed escalation or meeting adapters. See V2/V3 vision documents.
