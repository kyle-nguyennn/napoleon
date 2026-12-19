# Napoleon V3 — Executive operating system

Status: future product and implementation proposal. Depends on validated V2 federation.

## Vision
Human-led, AI-operated organizations. A founder or CTO convenes persistent departmental managers in an Executive War Room to deliberate across product, engineering, research, finance, marketing and operations. Participants represent actual operational units and their institutional memory, not temporary simulated personas.

## Executive experience
Choose participants, agenda, constraints, decision authority and meeting budget. Managers prepare independent evidence-backed briefs from their own state. Display freshness, uncertainty, risks, dependencies and conflicting positions. Human can address all participants or one manager, request evidence, interrupt, redirect or end deliberation. Modes: executive briefing, strategic brainstorming, architecture council, resource allocation, incident coordination, product review, decision meeting and retrospective.

```mermaid
flowchart TD
 A[Agenda and authority] --> B[Independent departmental briefs]
 B --> C[Parallel initial positions]
 C --> D[Bounded cross examination]
 D --> E[Alternatives and dissent synthesis]
 E --> F{Human approval}
 F -->|Revise| D
 F -->|Approve| G[Versioned decision]
 F -->|Reject| H[Archive]
 G --> I[Department commitments]
 I --> J[Verified execution and follow up]
```

## Protocol and persistence
Meeting coordinator controls turns, parallel preparation, round/token/time budgets and termination. Preserve independent initial positions to reduce anchoring; explicitly solicit dissent and evidence. Facilitator summarizes without inventing consensus. Meeting record includes participants, agenda, evidence references, messages, alternatives, dissent, decision version, approver, commitments and follow-up. Persist authorized transcript and concise rationale; provider-exposed reasoning only when permitted and opted in. Never extract hidden reasoning. Meeting state belongs to organization; departmental private state stays scoped.

## Decision-to-execution
Brainstorming is read-only by default. Approved decision becomes a durable record with owner, scope, budget, acceptance criteria and review date. Dispatch commitments via V2 outbox; each unit acknowledges or escalates. Track partial acceptance, failures and revisions; stale decisions cannot authorize new work. Human approval required for material commitments and external actions. Preserve independent verification, human merge approval and domain-specific controls.

## Example
CTO asks how to allocate resources before QuantPiece YC demo. QuantPiece manager presents remaining demo gaps; Napoleon manager proposes minimal enabling infrastructure; finance unit reports shared compute budget; facilitator identifies tradeoffs and dissent. CTO approves a bounded plan. Both managers receive versioned commitments and report verified outcomes at next review. Example is illustrative, not actual execution.

## Future implementation phases
- V3.0: meeting/session contracts, participant identity, evidence-backed briefs; depends on V2 registry and scoped status.
- V3.1: bounded multi-party deliberation, independent positions, facilitator and dissent; depends on V3.0.
- V3.2: human decision approval, commitment dispatch, reconciliation and follow-up; depends on V2 commitments and V3.1.
- V3.3: CLI war room and persistent executive dashboard; depends on V3.2.
- V3.4: organization-wide planning, scenario comparison and outcome evaluation; depends on pilot evidence.

## Acceptance
Real persistent managers participate with scoped evidence; independent initial briefs are retained; meeting budgets terminate loops; dissent survives synthesis; no unapproved action executes; approved decisions dispatch exactly-once logical commitments despite retries; recovery preserves meeting state; human can interrupt and audit. Evaluate decision quality, time-to-decision, commitment completion, cost and human correction rate against single-manager baseline.

## Commercial thesis
Napoleon is a provider-independent organizational control plane, not another coding assistant. Wedge: technical founders and small engineering teams coordinating heterogeneous agents. Expansion: persistent multi-department operations and executive coordination. Potential value: reduced coordination overhead, reusable institutional knowledge, auditable execution and shared resource optimization. Defensibility hypothesis: accumulated organizational workflows, integrations, evidence and performance history; not the group-chat UI alone.

Potential packaging: open/local core, paid team governance and collaboration, enterprise self-hosted deployment/support. Pricing, licensing, security certifications, demand and competitive differentiation are unvalidated hypotheses. Validate with founder interviews, design partners, paid pilots and measurable outcomes before committing to commercialization. Do not imply QuantPiece is abandoned or that Napoleon has traction.

See V2 and the separate product vision for positioning.
