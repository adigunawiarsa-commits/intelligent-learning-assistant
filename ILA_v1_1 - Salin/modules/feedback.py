from modules.adaptive import determine_level, LEVELS

def generate_feedback(score, details):
    strategy, instruction = LEVELS[determine_level(score)]
    missed = sorted({d["topic"] for d in details if not d["correct"]})
    return {"strategy": strategy, "instruction": instruction,
            "review": ", ".join(missed) if missed else "Tidak ada kesalahan pada soal ini."}
