# 03 Identity: invoice-reconciliation agent

- Gate A checked: signed by owner and security reviewer, 2026-12-30

## Identity
| Field | Value |
|---|---|
| Identity | `svc_agent_invoice_recon` (dedicated database role) |
| Type | Non-human service identity |
| Owner | Accounts payable lead |
| Reuses a human login? | No |
| Reuses a shared or tool token? | No |
| Credential storage | Company secrets manager, fetched at run time. Not stored in this workspace. |
| Credential lifetime | Rotated every 30 days; password expires 2027-03-31 |
| Directory identity (if used) | A dedicated agent identity in the company identity provider, owned by the same person |

## Reviewer check
- Dedicated, owned, no reused login: confirmed by IT security reviewer, 2026-12-30
