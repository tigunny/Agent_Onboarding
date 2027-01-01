# 06 Audit and offboarding

One job: make sure every action is recorded where the agent cannot change it, and that the agent can be stopped and removed.

## Inputs
- Working (this run): all earlier files in `runs/<agent-slug>/`
- Reference (every run): [../../_shared/onboarding-policy.md](../../_shared/onboarding-policy.md)

Do NOT load: other runs.

## Process
1. Say what gets logged: time, agent identity, owner, action, target, approval decision, result.
2. Say where it is logged: append-only storage the agent's identity cannot write or delete.
3. Write the emergency brake: who can pull it, and what it does (revoke credentials, stop queued work).
4. Write the offboarding plan: expiry date, renewal review, and the steps to disable the identity and revoke grants.
5. Add a sample log so reviewers can see the format.

## Outputs
- `runs/<agent-slug>/06-audit-and-offboarding.md`
- `runs/<agent-slug>/audit-log.sample.jsonl`

## Human check
**Gate C:** a reviewer confirms logging works and the kill switch was tested before the agent goes live.
