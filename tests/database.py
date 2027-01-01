"""Check fictional grants in an ephemeral, disconnected PostgreSQL container."""
from pathlib import Path
import subprocess as sp
import time

def docker(*args, sql=None):
    return sp.run(["docker", *args], input=sql, text=True, capture_output=True, check=True).stdout.strip()

def query(db, sql):
    return docker("exec","-i",cid,"psql","-X","-qAt","-U","postgres","-d",db,"-v","ON_ERROR_STOP=1",sql=sql)

example=Path(__file__).resolve().parents[1]/"runs/invoice-reconciliation-agent"
cid=docker("run","--pull=never","-d","--rm","--network=none","-e","POSTGRES_HOST_AUTH_METHOD=trust","postgres:16-alpine")
try:
    for i in range(60):
        try:
            docker("exec",cid,"pg_isready","-h","127.0.0.1","-U","postgres")
            break
        except sp.CalledProcessError:
            time.sleep(1)
    else:
        raise RuntimeError("Database did not start")
    query("postgres","CREATE DATABASE accounting_demo;")
    db="accounting_demo"
    query(db,"""CREATE ROLE accounting_owner;
    CREATE SCHEMA accounting AUTHORIZATION accounting_owner;
    SET ROLE accounting_owner;
    CREATE TABLE accounting.invoices(id int);
    CREATE TABLE accounting.purchase_orders(id int);
    CREATE TABLE accounting.payments(id int);
    CREATE TABLE accounting.private_notes(id int);
    INSERT INTO accounting.invoices VALUES (1);""")
    query(db,(example/"04-access-grants.sql").read_text(encoding="utf-8-sig"))
    prefix="SET ROLE svc_agent_invoice_recon; "
    for name in ("invoices","purchase_orders","payments"):
        query(db,prefix+"SELECT * FROM accounting."+name+";")
    for stmt in ("UPDATE accounting.invoices SET id=2;","SELECT * FROM accounting.private_notes;","CREATE TABLE accounting.extra(id int);"):
        try:
            query(db,prefix+stmt)
        except sp.CalledProcessError as e:
            if "permission denied" not in e.stderr: raise
        else:
            raise RuntimeError("Unexpected permission for "+stmt)
    if query(db,"SELECT id FROM accounting.invoices;")!="1": raise RuntimeError("Unexpected write")
    print("PASS: three reads allowed, update, unrelated read and schema creation denied.")
except sp.CalledProcessError as e:
    print(e.stderr)
    raise
finally:
    docker("rm","-f",cid)
