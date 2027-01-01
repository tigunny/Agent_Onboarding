import unittest, tempfile, shutil, json, re
from pathlib import Path
from unittest.mock import patch
import xml.etree.ElementTree as ET
import onboarding as o

class Workflow(unittest.TestCase):
    def test_example(self):
        self.assertIn("04 Gate B",o.status("invoice-reconciliation-agent"))
    def test_new(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            shutil.copytree(o.ROOT/"_templates",root/"_templates")
            with patch.object(o,"ROOT",root):
                with self.assertRaises(ValueError): o.new("../other")
                p=o.new("example")
                self.assertIn("01 Request",o.status("example"))
                with self.assertRaises(FileExistsError): o.new("example")
                for item in p.glob("*"):
                    if item.suffix not in {".md",".sql",".jsonl"}:continue
                    s=item.read_text(encoding="utf-8-sig").replace("[fill]","test")
                    item.write_text(s,encoding="utf-8")
                for name,stage,fields in o.CHECKS:
                    self.assertIn(stage,o.status("example"))
                    file=p/name
                    text=file.read_text(encoding="utf-8")
                    if name.startswith("02"):
                        text=re.sub(r"(?m)^(\| \d+ \|[^|]+\|) *\|",r"\1 answered |",text)
                    for field in fields:
                        text=text.replace("- "+field+":","- "+field+": Test Reviewer, 2026-12-31")
                    file.write_text(text,encoding="utf-8")
                self.assertIn("Human release",o.status("example"))
                f=p/"02-interview.md"
                f.write_text(f.read_text(encoding="utf8").replace("answered","Not sure",1),encoding="utf8")
                self.assertIn("Gate A",o.status("example"))
    def test_map(self):
        tree=ET.parse(o.ROOT/"maps/agent-onboarding.bpmn")
        ids={e.get("id") for e in tree.iter()}
        self.assertTrue({"Gate_A","Gate_B","Gate_C"}<=ids)
        for flow in tree.findall(".//{*}sequenceFlow"):
            self.assertIn(flow.get("sourceRef"),ids)
            self.assertIn(flow.get("targetRef"),ids)
    def test_signoff(self):
        for s in ["pending (demo)","Name, 2025-08-01","Alex, 2026-02-31",""]:
            self.assertFalse(o.signed("- Owner: "+s,"Owner"))
    def test_links(self):
        for p in o.ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)",p.read_text(encoding="utf-8-sig")):
                if not link.startswith(("https://","#")):
                    self.assertTrue((p.parent/link).exists(),(p,link))
