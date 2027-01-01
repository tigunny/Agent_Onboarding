# Agent Onboarding ICM: the pipeline

The flow in one line: a person asks for an agent, the request is interviewed, the agent gets its own identity, it gets only the access the task needs, a person approves sensitive actions and external transfers, and everything is logged with a way to shut it off and take it off the books.

| Stage | Job | Reads | Writes (in `runs/<agent-slug>/`) | Human check |
|---|---|---|---|---|
| [01 Request intake](stages/01_request-intake/CONTEXT.md) | Write down the business need, the owner and the task scope | The requester's ask | `01-request.md` | The named owner confirms the request |
| [02 Interview](stages/02_interview/CONTEXT.md) | Interview the agent request with a structured questionnaire | `01-request.md`, [`_shared/interview-questionnaire.md`](_shared/interview-questionnaire.md) | `02-interview.md` | **Gate A:** the owner and a security reviewer sign the interview |
| [03 Identity provisioning](stages/03_identity-provisioning/CONTEXT.md) | Give the agent its own identity, never a shared human token | `02-interview.md` (signed) | `03-identity.md` | Reviewer confirms the identity is dedicated and owned |
| [04 Scoped access](stages/04_scoped-access/CONTEXT.md) | Grant least-privilege access for the task, read-only by default | `02-interview.md`, `03-identity.md` | `04-access-grants.sql`, `04-access-review.md` | **Gate B:** the data owner approves the grants before they run |
| [05 Approval gate](stages/05_approval-gate/CONTEXT.md) | Set the rules for what the agent may do alone and what needs a person | `02-interview.md`, `04-access-review.md` | `05-approval-policy.md` | The owner signs the policy before go-live |
| [06 Audit and offboarding](stages/06_audit-offboarding/CONTEXT.md) | Turn on logging, the emergency brake, expiry and the offboarding plan | All earlier files | `06-audit-and-offboarding.md`, `audit-log.sample.jsonl` | **Gate C:** reviewer confirms logging and the kill switch work before go-live |

## Status

Status is whatever files exist in `runs/<agent-slug>/`. Templates and unsigned outputs are drafts. Follow the first unresolved check in order. A gate is passed only when the sign-off line in that file names a person and a date.

## Factory and product

- Factory (same every run): `_shared/`, `_templates/`, the stage contracts.
- Product (new every run): `runs/<agent-slug>/`.
