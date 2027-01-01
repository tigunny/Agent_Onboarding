# Onboarding policy (demo)

The rules every agent run follows. They mirror how a careful company onboards a person.

1. **Every agent has a named human owner.** No owner, no agent.
2. **Every agent gets its own identity.** Never a person's login, never a shared admin key, never a token borrowed from another tool.
3. **Least privilege for the task at hand.** Read-only by default. Only the schemas and tables the task needs. No DDL. A connection limit. An expiry date.
4. **Extra rights are time-boxed.** Write access, if ever needed, is requested for one task, approved by a person, and expires on its own (just-in-time).
5. **Changes to business records, sends, spending, deletion and external transfers require approval or are prohibited. A signed policy can allow a specific internal report destination.** If nobody answers, the action does not happen (fail closed).
6. **Everything is logged where the agent cannot change it.** Append-only. The agent has no write or delete rights on its own log.
7. **There is always an off switch.** One action revokes the agent's credentials and stops its queued work.
8. **Every agent has an end date.** Access expires unless a person renews it after review.
9. **Credentials never live in files.** Passwords and tokens are issued by a secrets manager at run time and are never written into this workspace.
