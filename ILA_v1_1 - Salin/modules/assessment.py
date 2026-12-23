import json
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]/"knowledge_base"
KINDS=("diagnostik","formatif","sumatif")
def load_questions(module_id,kind):
    if kind not in KINDS: raise ValueError("Jenis asesmen tidak dikenal")
    bank=json.loads((BASE/"bank_soal.json").read_text(encoding="utf-8"))
    items=[q for q in bank if q["module"]==module_id and q["kind"]==kind]
    if not items: raise ValueError("Bank soal belum tersedia")
    return items
def grade(questions,answers):
    if not questions or any(answers.get(q["id"]) not in q["options"] for q in questions):
        raise ValueError("Jawab seluruh soal.")
    details=[dict(id=q["id"],topic=q["topic"],correct=answers[q["id"]]==q["answer"],
        question=q["question"],selected=answers[q["id"]],answer=q["answer"],
        feedback=q["feedback"],reference=q["reference"],difficulty=q["difficulty"]) for q in questions]
    return round(100*sum(d["correct"] for d in details)/len(details),2),details
