# 05 Approval policy: invoice-reconciliation agent

| Action | Rule | Approver |
|---|---|---|
| Read the three accounting tables | Allowed alone | none needed |
| Write the weekly mismatch report to the reports folder | Allowed alone | none needed |
| Change any accounting data | Never allowed (no grant exists) | n/a |
| Send an email or message | Needs approval, every time | Accounts payable lead |
| Export data outside the company boundary | Needs approval, every time | Owner and IT security reviewer |
| Request write access (just-in-time) | Needs approval, one task only, expires after | Data owner |

## Timeouts
An approval request that is not answered within one business day is denied. Nothing happens until a person says yes (fail closed).

## Owner sign-off
- Owner sign-off: pending (demo)
