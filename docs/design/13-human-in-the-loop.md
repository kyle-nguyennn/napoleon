# Human intervention

Status: proposed.

Human directives are authoritative within system safety and permission constraints. Authenticate the local operator; persist each directive with identity, timestamp, scope and revision. Proposed commands: napo pause, napo instruct manager "guidance", napo resume, napo status. Pause stops new scheduling, not necessarily running subprocesses; expose explicit cancellation separately. Acknowledge directives and show affected tasks. Manager revises contracts, notifies affected agents and reschedules as needed. Reject stale results at acceptance gates; never silently weaken protected tests. Require explicit human merge approval. Journal directives, acknowledgments and outcomes. Remote control must use authenticated transport.

Proposed modules: control/{intervention,directives}.py.

Acceptance: a correction invalidates superseded results, pause prevents new dispatch, resume respects current contracts, unauthorized directives are rejected, and all interventions are replayable.

## Native team intervention
Forward directives through validated harness controls where available; otherwise stop new global dispatch, cancel/restart at safe task boundaries or await completion and reject stale results. Never claim a native child was paused or notified without acknowledgment. Track parent and child scope and enforce contract revisions at global acceptance.
