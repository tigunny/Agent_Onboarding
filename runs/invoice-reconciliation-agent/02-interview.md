# Agent interview: invoice-reconciliation agent

- Agent name: invoice-reconciliation agent
- Run slug: invoice-reconciliation-agent
- Interviewed by: Accounts payable lead (owner) with IT security reviewer (both fictional)
- Date: 2026-12-30

Questions 1 to 10 are Dustin Hauer's checklist, "10 questions to ask before giving one access to your business" ("AI in plain English"). Questions 11 to 14 are onboarding details this workspace adds.

## The job

| # | Question | Answer |
|---|---|---|
| 11 | What job is this agent hired to do, in one sentence? | Compare supplier invoices with purchase orders and payments, and list mismatches for a person to review. |
| 12 | Who is the named human owner? | Accounts payable lead |
| 13 | Which environment: development, staging or production? | Production data, read-only. Built and tested in staging first. |
| 14 | When does this access end, and who reviews renewal? | 2027-03-31. The owner and the security reviewer review before any renewal. |

## Dustin Hauer's 10 questions

| # | Question | Answer | Pillar |
|---|---|---|---|
| 1 | Which files can it read? | Three tables in the `accounting` schema: `invoices`, `purchase_orders`, `payments`. Nothing else. | Least privilege |
| 2 | What can it edit or delete? | Nothing in the database. It writes only its own report file to the reports folder. | Least privilege |
| 3 | Can it send emails without approval? | No. It does not send email. The report is picked up by a person. | Approval gates |
| 4 | Can it spend money or issue refunds? | No. No payment system access at all. | Approval gates |
| 5 | Does it have its own account? | Yes. A dedicated database role, `svc_agent_invoice_recon`, not a person's login. | Scoped identities |
| 6 | Where does my data go? | Read inside the company boundary. The report stays in the company reports folder. No outside service receives the data. | Scoped identities |
| 7 | Who's responsible for what it does? | The accounts payable lead, named as owner on the agent's identity. | Scoped identities |
| 8 | Can I see a record of what it did? | Yes. Every query and report write goes to an append-only log the agent cannot change. | Audit trail |
| 9 | Can I undo its mistakes? | It cannot change accounting data. A wrong report is replaced by rerunning it; the database is untouched. | Audit trail |
| 10 | How do I shut it off immediately? | Disable the role (`NOLOGIN`) and revoke its grants. The owner and IT security can both do it. | Audit trail |

## Decision

- Recommended access: read-only `SELECT` on `accounting.invoices`, `accounting.purchase_orders`, `accounting.payments`; write only to its own reports folder; connection limit 3; expires 2027-03-31.
- Recommended approval gates: any request for write access to the database, any email, any export outside the company boundary. None are expected for this job.
- Gate A sign-off (owner): Accounts payable lead, 2026-12-30
- Gate A sign-off (security reviewer): IT security reviewer, 2026-12-30
