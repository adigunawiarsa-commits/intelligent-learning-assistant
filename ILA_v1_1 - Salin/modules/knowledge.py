import json
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]/"knowledge_base"
def load_modules():
    return json.loads((BASE/"modules.json").read_text(encoding="utf-8"))
def get_module(module_id):
    return next(m for m in load_modules() if m["id"]==module_id)
def retrieve(module_id, question):
    """Pencarian kata kunci; batasi ke modul aktif."""
    m=get_module(module_id)
    entries=[dict(s,id=f'{module_id}-S{i+1}',reference=m["reference"]) for i,s in enumerate(m["sections"])]
    matches=[s for s in entries if any(k.lower() in question.lower() for k in s["keywords"])]
    return matches or entries
