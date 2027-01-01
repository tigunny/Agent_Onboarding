-- 04 Scoped access: invoice-reconciliation agent (DEMO, fictional database)
-- PostgreSQL. Read-only on three tables in the accounting schema.
-- Run only after Gate B is signed by the data owner.
-- No password appears here. Set it from the secrets manager at run time, for example:
--   \password svc_agent_invoice_recon

-- 1. Its own login role, with nothing extra.
CREATE ROLE svc_agent_invoice_recon
    LOGIN
    NOSUPERUSER
    NOCREATEDB
    NOCREATEROLE
    NOINHERIT
    NOREPLICATION
    CONNECTION LIMIT 3
    VALID UNTIL '2027-03-31 00:00:00+00';

COMMENT ON ROLE svc_agent_invoice_recon IS
    'AI agent: invoice reconciliation. Owner: accounts payable lead. Read-only. Review before 2027-03-31.';

-- 2. Start from nothing.
REVOKE ALL ON DATABASE accounting_demo FROM svc_agent_invoice_recon;
REVOKE ALL ON SCHEMA accounting FROM svc_agent_invoice_recon;

-- 3. Let it connect and see the schema, but not create anything in it.
GRANT CONNECT ON DATABASE accounting_demo TO svc_agent_invoice_recon;
GRANT USAGE ON SCHEMA accounting TO svc_agent_invoice_recon;
REVOKE CREATE ON SCHEMA accounting FROM svc_agent_invoice_recon;
REVOKE CREATE ON SCHEMA public FROM svc_agent_invoice_recon;

-- 4. Read-only on exactly the three tables the task needs.
GRANT SELECT ON TABLE
    accounting.invoices,
    accounting.purchase_orders,
    accounting.payments
TO svc_agent_invoice_recon;

-- 5. Make sure it cannot write, even by accident.
REVOKE INSERT, UPDATE, DELETE, TRUNCATE, REFERENCES, TRIGGER
    ON TABLE accounting.invoices, accounting.purchase_orders, accounting.payments
    FROM svc_agent_invoice_recon;

-- 6. Future tables require explicit access for this agent,
--    and only if someone grants them explicitly. No blanket default write access.
ALTER DEFAULT PRIVILEGES FOR ROLE accounting_owner IN SCHEMA accounting
    REVOKE ALL ON TABLES FROM svc_agent_invoice_recon;

-- 7. Read-only transactions by default for this role.
ALTER ROLE svc_agent_invoice_recon SET default_transaction_read_only = on;

-- 8. Check the result (read-only queries).
SELECT grantee, table_schema, table_name, privilege_type
FROM information_schema.role_table_grants
WHERE grantee = 'svc_agent_invoice_recon'
ORDER BY table_name, privilege_type;

SELECT rolname, rolcanlogin, rolsuper, rolcreatedb, rolcreaterole, rolconnlimit, rolvaliduntil
FROM pg_roles
WHERE rolname = 'svc_agent_invoice_recon';
