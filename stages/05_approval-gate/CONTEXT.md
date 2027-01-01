# 05 Approval gate

One job: write down what the agent may do on its own and what must wait for a person.

## Inputs
- Working (this run): `runs/<agent-slug>/02-interview.md`, `runs/<agent-slug>/04-access-review.md`
- Reference (every run): [../../_shared/onboarding-policy.md](../../_shared/onboarding-policy.md)

Do NOT load: other runs.

## Process
1. List every action the agent can take.
2. Mark each one: allowed alone (read-only or an explicitly preapproved internal report), needs approval (write, send, spend, delete, anything leaving the boundary), or never allowed.
3. Name who approves, how long a request waits, and what happens on timeout. Timeout means no (fail closed).
4. If a task truly needs write access, describe the just-in-time request: one task, one approval, automatic expiry.

## Outputs
- `runs/<agent-slug>/05-approval-policy.md`

## Human check
The owner signs the policy before go-live.
