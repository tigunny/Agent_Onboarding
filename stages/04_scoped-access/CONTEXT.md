# 04 Scoped access

One job: grant the agent only the access its task needs, read-only by default.

## Inputs
- Working (this run): `runs/<agent-slug>/02-interview.md`, `runs/<agent-slug>/03-identity.md`
- Reference (every run): [../../_shared/onboarding-policy.md](../../_shared/onboarding-policy.md)

Do NOT load: other runs, audit files.

## Process
1. List the exact schemas, tables or folders from interview questions 1 and 2.
2. Write `04-access-grants.sql`: a login role with no superuser, create-database or create-role rights, a connection limit, a password expiry and separate access cutoff, `SELECT` only on the listed tables, and default privileges that leave future tables inaccessible until approved.
3. Write `04-access-review.md`: what was granted, what was deliberately not granted, and how to check it.
4. Do not run the script. A person runs it after Gate B.

## Outputs
- `runs/<agent-slug>/04-access-grants.sql`
- `runs/<agent-slug>/04-access-review.md`

## Human check
**Gate B:** the data owner reads the grants and approves them before anyone runs them.
