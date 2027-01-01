# 01 Request intake

One job: write down why an agent is wanted, who owns it, and what task it will do.

## Inputs
- Working (this run): the requester's ask, in their words.
- Reference (every run): [../../_shared/onboarding-policy.md](../../_shared/onboarding-policy.md)

Do NOT load: other runs, the SQL grants, the audit files.

## Process
1. Copy [../../_templates/agent-run/](../../_templates/agent-run/) to `runs/<agent-slug>/`.
2. Write `01-request.md`: the business need, the task, the systems involved, the proposed owner, and what "done" looks like.
3. If no person will own the agent, stop here.

## Outputs
- `runs/<agent-slug>/01-request.md`

## Human check
The named owner reads `01-request.md` and confirms it says what they meant.
