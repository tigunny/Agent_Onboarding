# 04 Access review: invoice-reconciliation agent

Script: [04-access-grants.sql](04-access-grants.sql)

## Granted
| What | Why |
|---|---|
| `CONNECT` on `accounting_demo` | It has to reach the database |
| `USAGE` on schema `accounting` | It has to see the schema the tables live in |
| `SELECT` on `accounting.invoices`, `accounting.purchase_orders`, `accounting.payments` | The three tables the interview named (question 1) |
| Connection limit 3 | Stops a runaway loop from opening hundreds of sessions |
| `VALID UNTIL '2027-03-31'` | Password expires. Disable login and stop active sessions separately |
| `default_transaction_read_only = on` | Every session starts read-only |

## Deliberately not granted
| What | Why not |
|---|---|
| `INSERT`, `UPDATE`, `DELETE`, `TRUNCATE` | The job only reads and reports (question 2) |
| `CREATE` on any schema, any DDL | The agent never changes structure |
| Other schemas or tables | Not needed for the task |
| Superuser, create role, create database | Never for an agent |
| Any person's login | It has its own identity |

## If write access is ever needed
Not expected. If it is, it goes through a just-in-time request: one task, approved by the data owner, granted to a separate role, and removed when the task ends.

## Gate B
- Data owner approval: pending (demo)
