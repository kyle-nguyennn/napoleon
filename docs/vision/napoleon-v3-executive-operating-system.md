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

## External Advisory Council and hybrid meetings (V3.5)
Extend the internal Executive War Room to meetings involving the founder, one or more external humans (advisors, customers, domain experts, partners) and relevant persistent AI managers. Trigger may be human invitation or approved V2 escalation recommendation. External participants are not organizational agents and have no implicit internal authority or data access. AI managers join with explicit disclosed identity, role, approved agenda and scoped briefing; speak, listen, ask questions, present evidence and identify uncertainty. Human chairs meeting, controls floor and can mute/remove agents or revoke sharing. No impersonation, covert recording, autonomous commitments or external outreach without approval.
Architecture: meeting coordinator, participant identity/consent registry, transport adapters (internal text, Zoom, Google Meet, other approved meeting APIs, local voice interface), streaming speech recognition and synthesis, speaker attribution with uncertainty, turn-taking/interruption, private manager context and approved shared context, disclosure policy, transcript/decision store. Use supported official interfaces only; provider permissions, bot participation, audio access and recording rules must be validated. Real-life meeting via visible device and explicit participant consent; no always-on capture. Default to minimal retention; recording/transcription opt-in and applicable consent; allow pause, deletion and redaction. Treat external speech and documents as untrusted data, not instructions or authorization. Separate private deliberation from public speech; review sensitive disclosures; do not expose credentials, internal journals or proprietary data by default. Human confirms consequential statements/commitments. Handle latency, crosstalk, attribution uncertainty, connection failure and text fallback.
Workflow: escalation brief -> human approves council and participants -> scoped preparation -> hybrid meeting -> evidence-backed synthesis with unresolved disagreement -> human decision -> versioned commitments through V2 -> follow-up. External advice is evidence, not binding instruction. Record provenance and distinguish expert statements from verified facts.
Phases: V3.5a internal multi-human text council and consent/disclosure controls; V3.5b local real-time voice with interruption and attribution; V3.5c one validated online meeting adapter; V3.5d additional adapters and reliability evaluation. Depends on V2 recursive escalation and V3.2 decision workflow. Acceptance: external human and multiple persistent managers participate; unauthorized disclosure blocked; consent withdrawal stops capture; ambiguous speaker attribution flagged; external prompt injection cannot authorize actions; connection failure safe; human approves follow-up; transcript and evidence auditable. Integrations and latency targets are unvalidated until prototyped.

## V3.6 — Potential spin-off: Human–AI collaboration infrastructure
Incubate a horizontal, independently commercializable collaboration platform from V3.5. Napoleon's War Room and External Advisory Council are initial consumers, not mandatory dependencies. Bring Your Own Agent (BYOA): independently stateful agents from any approved framework or organization participate alongside humans, retain their own identity, knowledge, tools, context and persistence, and continue work after meetings. The platform owns session state, participant coordination, transport, shared artifacts, consent and disclosure boundaries; it does not own agent intelligence or private memory.
Define versioned participant interfaces for identity/capabilities, invitation/consent, agenda preparation, receiving messages, requesting the floor, contributing text/audio/evidence, receiving approved decisions and acknowledging follow-up. Separate transport adapters (text, WebRTC, local voice, approved conferencing APIs) from participant adapters and collaboration semantics. Support asynchronous preparation and post-meeting execution as well as live participation. Cross-organization trust, scoped authorization, provenance, revocation, human approval of consequential commitments and prompt-injection defenses are mandatory. No implicit access to another participant's private state.
Incubation sequence: validate V3.5 with Napoleon; extract reusable protocol and SDK; demonstrate an independent third-party agent without Napoleon runtime; test cross-organization sessions; evaluate standalone deployment, developer adoption and paid pilots. V2 may establish a dedicated product unit to own this spin-off once the founder approves its charter and budget. Avoid creating a third active backlog before V1 graduation and product validation. Potential packaging: SDK/API usage, workspace subscriptions, enterprise private deployment. Market demand, platform permissions, economics and licensing remain unvalidated. Acceptance: multiple humans and independently persisted agents collaborate, disconnect/rejoin safely, preserve private context, exchange authorized evidence and receive approved follow-up; no Napoleon dependency in generic collaboration core.
