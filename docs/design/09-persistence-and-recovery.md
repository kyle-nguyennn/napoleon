# Persistence And Recovery

Status: proposed.

Use SQLite for durable task state, attempts, events and evidence. Proposed lifecycle: pending, ready, assigned, running, verification, review, awaiting approval, completed or blocked. Reconcile orphan processes after restart; use idempotent job IDs.
