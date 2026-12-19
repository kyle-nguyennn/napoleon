# System Architecture

Status: proposed.

Copilot provides reasoning; Python provides deterministic scheduling, subprocess execution and state. External harnesses retain independent authentication.

```mermaid
flowchart TD
 M[Manager] --> P[Task contracts]
 P --> Q[Independent QA]
 P --> W[Worker pool]
 Q --> V[Verification]
 W --> V
 V --> H[Human approval]
```
