# -*- coding: utf-8 -*-
from pathlib import Path
p = Path(__file__).resolve().parent / "prd.html"
t = p.read_text(encoding="utf-8")
checks = {
    "exists_size": p.stat().st_size,
    "has_source": 'id="prd-source"' in t,
    "has_title": "EMS PRD v1.2.0" in t,
    "has_md_body": "维修方案模板" in t,
    "has_loader": "loadPrd" in t,
    "has_marked_use": "marked.use" in t,
}
print(checks)
assert checks["has_source"] and checks["has_md_body"] and checks["has_loader"]
print("OK")
