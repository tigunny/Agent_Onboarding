# 01 Request: invoice-reconciliation agent

- Run slug: invoice-reconciliation-agent
- Requested by: Accounts payable lead (fictional, "Northwind Demo Co.")
- Proposed owner: Accounts payable lead
- Date: 2026-12-30

## Business need
Every week someone in accounts payable compares supplier invoices against purchase orders and payments, and lists the ones that don't match. It takes most of a day and mistakes slip through at month end.

## Task
Read invoices, purchase orders and payments from the accounting database. Produce a list of mismatches for a person to review. The agent does not fix anything itself.

## Systems involved
- Accounting database (PostgreSQL, fictional): schema `accounting`
- A shared folder for the weekly mismatch report

## Done looks like
A weekly mismatch report a person can check in under an hour, with no changes made to the accounting data by the agent.

## Owner confirmation
- Owner confirmed: Accounts payable lead, 2026-12-30
