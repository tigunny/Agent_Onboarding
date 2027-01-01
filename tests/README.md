# Checking the workflow

Run `python -m unittest discover -s tests -v` from the project root. Tests use temporary drafts and fictional sign-offs. They check stage order, review blocks, duplicate creation, links and BPMN references. Status checks only inspect document fields and adjacent sample hash labels. They cannot prove that a human signed or that a log is tamper-proof.

For a disposable PostgreSQL 16 test with Docker running, run `python tests/database.py`. The test requires the local postgres:16-alpine image. It uses a fresh network-isolated container without host mounts, applies the demo SQL to empty fixture tables, verifies read access, checks write denial, and removes its own container. No credentials or external databases are used. This does not sign Gate B or test a deployed service.
