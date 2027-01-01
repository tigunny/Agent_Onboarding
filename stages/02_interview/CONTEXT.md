# 02 Interview

One job: interview the agent request with a structured questionnaire before it gets any access.

## Inputs
- Working (this run): `runs/<agent-slug>/01-request.md`
- Reference (every run): [../../_shared/interview-questionnaire.md](../../_shared/interview-questionnaire.md), [../../_shared/onboarding-policy.md](../../_shared/onboarding-policy.md)

Do NOT load: other runs, provisioning scripts.

## Process
1. Copy the questionnaire into `runs/<agent-slug>/02-interview.md`.
2. Answer every question with the owner. "Not sure" is an allowed answer and blocks Gate A until resolved.
3. Write the recommended access and approval gates from the answers.
4. Flag anything that writes, sends, spends, deletes or leaves the company boundary.

## Outputs
- `runs/<agent-slug>/02-interview.md`

## Human check
**Gate A:** the owner and a security reviewer read the interview and sign it. Nothing is provisioned before both signatures.
