# 06 Audit and offboarding: invoice-reconciliation agent

## What is logged
Time, agent identity, owner, action, target, approval decision (if any), result. See [audit-log.sample.jsonl](audit-log.sample.jsonl).

## Where
- Database statement logging for `svc_agent_invoice_recon`, shipped to append-only storage.
- The agent's identity has no rights to change or delete its own log entries.
- Each entry carries the hash of the one before it, so a removed or edited entry breaks the chain.

## Emergency brake
- Who: the owner or IT security.
- What: `ALTER ROLE svc_agent_invoice_recon NOLOGIN;`, end its open sessions, and pause its schedule.
- Target: stopped within minutes, tested before go-live.

## Offboarding
1. On 2027-03-31 the password expires. Schedule NOLOGIN, session termination and a scheduler pause separately.
2. Before renewal, the owner and security reviewer re-run the interview and check the log.
3. To remove it: disable login, revoke grants, delete the secret from the secrets manager, keep the logs.

```sql
-- Offboarding (demo)
ALTER ROLE svc_agent_invoice_recon NOLOGIN;
REVOKE ALL ON TABLE accounting.invoices, accounting.purchase_orders, accounting.payments FROM svc_agent_invoice_recon;
REVOKE USAGE ON SCHEMA accounting FROM svc_agent_invoice_recon;
REVOKE CONNECT ON DATABASE accounting_demo FROM svc_agent_invoice_recon;
```

## Gate C
- Logging and kill switch tested: pending (demo)
