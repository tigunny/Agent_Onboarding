# 03 Identity provisioning

One job: give the agent its own identity, tied to its named owner.

## Inputs
- Working (this run): `runs/<agent-slug>/02-interview.md`, signed at Gate A.
- Reference (every run): [../../_shared/onboarding-policy.md](../../_shared/onboarding-policy.md)

Do NOT load: the interview questionnaire, other runs.

## Process
1. Check Gate A is signed. If not, stop.
2. Propose a dedicated identity named for the agent, for example `svc_agent_<name>`, with the owner recorded on it.
3. Record how credentials are issued (secrets manager, short-lived where possible) and when they expire. Never write a credential into a file.
4. Record that no human login and no shared token is reused.

## Outputs
- `runs/<agent-slug>/03-identity.md`

## Human check
A reviewer confirms the identity is dedicated to this agent, has an owner, and reuses nobody's login.
