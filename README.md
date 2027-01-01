# Agent_Onboarding
The Agent_Onboarding ICM workspace includes reusable templates, interview questions, PostgreSQL examples, approval policies, audit logs, and a complete fictional invoice reconciliation example.

**Interview an AI agent before you give it access.** This is Christopher Haigood’s companion workspace for *Interview Your Agent Before You Hire It*, Episode 1, Part 5. Each folder describes one decision. A reviewer can follow the entire process with a text editor.

## Start with the invoice agent

Open the [request](runs/invoice-reconciliation-agent/01-request.md), then the [answered interview](runs/invoice-reconciliation-agent/02-interview.md). The accounts payable lead needs a list of discrepancies. The agent can read invoices, purchase orders and payments. A person handles corrections. Look at entry 4 of the [sample audit log](runs/invoice-reconciliation-agent/audit-log.sample.jsonl) to see a denied update.

**Where the example stops.** Gate A is signed in the fictional scenario. [Gate B](runs/invoice-reconciliation-agent/04-access-review.md) is pending. The later files illustrate proposed controls. They do not authorize deployment.

```mermaid
flowchart TD
 R[01 Request and owner confirmation] --> I[02 Interview]
 I --> A{A · Owner and security sign?}
 A -->|Revise| I
 A -->|Yes| D[03 Dedicated identity]
 D --> S[04 Scoped access]
 S --> B{B · Data owner approves?}
 B -->|Revise| S
 B -->|Yes| P[05 Owner signs action policy]
 P --> L[06 Audit and offboarding]
 L --> C{C · Logging and stop drill pass?}
 C -->|Retry| L
 C -->|Yes| V[Human release decision and periodic review]
```

[Stage contracts](CONTEXT.md) · [Process map](maps/agent-onboarding.bpmn) · [Policy](_shared/onboarding-policy.md) · [Blank interview](_shared/interview-questionnaire.md)

## Onboard another agent

1. Use a **private working copy** for real reviews. Copy [_templates/agent-run](_templates/agent-run/) to a fresh folder under `runs/` named for the agent. Alternatively, use the commands below.
2. Start at [request intake](stages/01_request-intake/CONTEXT.md). Name an owner, define the smallest useful job and decide whether a scheduled query would suffice. Stop if no person owns the outcome.
3. Follow [CONTEXT.md](CONTEXT.md) in order. Replace every `[fill]` with a concrete answer. Record human decisions as `Name, YYYY-MM-DD` in the designated fields. Leave pending decisions blank. Changes to scope invalidate dependent reviews. Clear their sign-offs and send the revised documents back to reviewers.
4. Before release, verify effective permissions, run a stop drill, test the log and document the next review. Store evidence in your access-controlled system. Keep secrets, customer data and private approvals out of public repositories.

### Optional local helper

Use Python 3.10+ from this directory. No packages, credentials or network access are required.

```sh
python onboarding.py status invoice-reconciliation-agent
python onboarding.py new weekly-report
python onboarding.py status weekly-report
python -m unittest discover -s tests
```

The helper copies templates and identifies the first missing decision. It never provisions accounts, runs SQL, verifies a signature, approves a release or enforces runtime policy. Human reviewers must verify the evidence independently. The [assistant instructions](AGENTS.md) and [Claude entry point](CLAUDE.md) describe the same handoffs.

## Database example

The [PostgreSQL example](runs/invoice-reconciliation-agent/04-access-grants.sql) assumes a disposable database with the named schemas and tables. See the [sandbox test](tests/README.md). The default read-only setting is a convenience. Review effective privileges including PUBLIC, memberships, functions, ownership and future grants. PostgreSQL [VALID UNTIL](https://www.postgresql.org/docs/current/sql-createrole.html) sets password expiration only. Schedule login disablement, session termination and secret revocation separately. The sample hashes are illustrative. Use an independently protected audit service for real deployments.

## Credits

The workflow uses the [Interpretable Context Methodology](https://arxiv.org/abs/2603.16021) by Jake Van Clief and David McDermott. Questions 1–10 are credited to Dustin Hauer, *AI in plain English*. Questions 11–14 add job scope, ownership, environment and renewal. The company, approvals, data and log entries are fictional.

## License

The original software and documentation are available under the [MIT License](LICENSE). Third-party materials remain subject to their respective terms.
