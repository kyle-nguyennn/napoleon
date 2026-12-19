# Execution Isolation

Status: proposed.

One worktree and branch per task. Worktrees are not security sandboxes: restrict filesystem, credentials and network separately. Never allow workers to push to protected branches.
