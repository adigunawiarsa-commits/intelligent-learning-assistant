from collections import defaultdict

def competency_summary(results):
    totals = defaultdict(lambda: [0, 0])
    for r in results:
        for d in r["details"]:
            totals[d["topic"]][0] += int(d["correct"])
            totals[d["topic"]][1] += 1
    return [{"Kompetensi": k, "Benar": v[0], "Butir": v[1],
             "Persentase benar": round(100*v[0]/v[1], 1)}
            for k,v in sorted(totals.items())]
