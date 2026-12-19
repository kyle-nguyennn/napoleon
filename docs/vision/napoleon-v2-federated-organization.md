# Napoleon V2 — Federated organization

Status: future implementation proposal, not committed delivery scope.

## Product objective
Enable a founder/CTO to manage persistent autonomous departments, each led by a logical manager backed by replaceable models and harnesses. Initial design partners: Napoleon platform engineering and QuantPiece product engineering. Extend to research, operations, marketing and finance through distinct charters, tools, policies and evaluation criteria; do not assume engineering QA fits every function.

## Architecture
```mermaid
flowchart TD
 H[Human executive] --> O[Organization control plane]
 O --> N[Napoleon platform unit]
 O --> Q[QuantPiece product unit]
 O --> F[Future functional unit]
 N --> ND[(Owned state)]
 Q --> QD[(Owned state)]
 F --> FD[(Owned state)]
 N <--> B[Authorized message bus]
 Q <--> B
 F <--> B
 O --> R[Shared resource ledger]
```

Each unit has stable identity, charter, manager, objectives, team registry, knowledge, roadmap, decision register, risk register, journal and budget. Unit state remains authoritative locally; corporate state owns strategy, shared budgets, cross-unit commitments and policy. Recursive unit abstraction permits teams and departments, with explicit delegation and bounded hierarchy depth. Start with two local instances, not distributed microservices.

## Proposed layout
```text
~/.napoleon/
  organizations/<org-id>/
    charter.md
    strategy.md
    organization.yaml
    organization.db
    decisions/
    meetings/
    shared/{policies,knowledge,contracts}/
    units/<unit-id>/
      charter.md
      manager.yaml
      state.db
      knowledge/
      roadmap/
      decisions/
      risks/
      agents/
      sessions/
      journal.md
  infrastructure/{providers,models,harnesses,tools}.yaml
```
Paths illustrative; configurable roots and independent process/storage ownership required. Shared knowledge is explicitly published with provenance and access policy, never implicit access to another unit's private files.

## Coordination
Versioned unit registry, authenticated discovery, status/briefing snapshots with freshness and evidence, asynchronous request/response and capability requests, negotiated commitments with owner/deadline/acceptance criteria, escalation of conflicting priorities, and organization-level decision records. Persist messages before delivery; use idempotency, acknowledgments, retry and dead-letter handling. Avoid distributed transactions: approved commitments use durable outbox and reconciliation; partial failure visible to operator.

## Resource governance
Parent allocates budgets and priorities; units optimize within reservations. Shared provider quotas and GPU capacity require atomic reservations and reconciliation, not independent optimistic accounting. Unknown cost explicit. Prevent double counting nested execution. Enforce policy inheritance with explicit delegated authority; no child can expand its own permissions. Finance or marketing agents cannot spend money or publish externally without authorized gates.

## Implementation phases (future)
- V2.0: unit manifests, migration, isolated roots and lifecycle; depends on V1 persistence and identity contracts.
- V2.1: organization registry, authenticated unit APIs, status and durable inter-unit messaging; depends on V2.0.
- V2.2: cross-unit commitments, escalation, corporate decisions and shared budget reservations; depends on V2.1 and V1 resource telemetry.
- V2.3: CLI organization tree/status/chat, local two-unit pilot, recovery and security tests; depends on V2.2.
- V2.4: optional remote federation and non-engineering unit templates after pilot evidence.

## Exit criteria
Two independent units retain identity across manager replacement and restart; negotiate a dependency with evidence; recover interrupted delivery without duplicate commitment; enforce shared budget under concurrency; deny unauthorized cross-unit access; human can inspect and override decisions. QuantPiece and Napoleon pilot demonstrates actual cross-unit delivery. No claim of autonomous company operation until validated.

## Risks and non-goals
Avoid premature distributed infrastructure, uncontrolled agent recursion, stale status, prompt injection across units, conflicting ownership and runaway resource consumption. V2 is not an ERP, autonomous legal entity or replacement for human accountability. V3 adds executive deliberation.

## Recursive goal decomposition and escalation (V2.2 extension)
Every organizational unit and leaf agent receives a versioned goal contract: intent, desired outcomes, constraints, authority, budget, acceptance criteria, deadline and parent goal ID. Interpret abstract goals, ask clarifying questions, propose bounded subgoals and dependencies, assess competence, capacity, information, authority, verification and risk before committing. Propagate constraints downward; aggregate evidence, estimates, assumptions, dissent and unresolved risks upward. Parent must reconcile coverage, conflicting dependencies and shared budgets; do not average child confidence or treat model self-confidence as calibrated probability. Status: feasible, conditional, clarification needed, internal support needed, external expertise needed, infeasible. Evidence freshness and unknowns explicit. Reassess on new evidence or scope revision. Escalate at any depth for missing expertise, authority, resources, evidence, verification or material risk; stop affected execution when necessary. Parent resolves within authority, routes to another unit or escalates; bounded retries, deadlines and deduplication prevent escalation loops. Preserve original source and dissent; human receives actionable options and recommendation for external advisory council when internal resolution is insufficient. External request includes precise questions, expertise needed, evidence gaps, urgency, cost and disclosure scope; human approves outreach. No external action implied by recommendation.
Acceptance: abstract goal decomposes across three levels with traceable coverage; missing capability at leaf propagates to executive; parent resolves internal dependency or recommends external expertise; stale revisions rejected; no false commitment, hidden dissent or unauthorized execution. V1 planning contracts remain reusable; full recursive protocol deferred to V2.

## Future product incubation
A founder may charter a new independent product unit with its own manager, persistence, roadmap, budget and authority. A candidate is the human–AI collaboration infrastructure extracted from V3.5/V3.6; see [V3](napoleon-v3-executive-operating-system.md). This is a potential spin-off, not a committed V2 deliverable or a third active backlog. Founder approval and validated opportunity precede incubation.
