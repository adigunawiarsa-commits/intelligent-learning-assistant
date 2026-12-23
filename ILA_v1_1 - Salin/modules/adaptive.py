from statistics import mean
LEVELS={
 "Dasar":("Remedial","Gunakan contoh konkret dan petunjuk satu langkah."),
 "Menengah":("Penguatan","Terapkan konsep pada latihan terarah dan jelaskan strategi."),
 "Lanjut":("Pengayaan","Analisis kasus dan pertimbangkan batas kesimpulan."),
 "Belum dinilai":("Orientasi","Kerjakan diagnostik terlebih dahulu.")}
def determine_level(score):
    if not 0<=score<=100: raise ValueError("Skor harus 0–100")
    return "Dasar" if score<60 else "Menengah" if score<80 else "Lanjut"
def profile(results):
    diagnostic=[r["score"] for r in results if r["kind"]=="diagnostik"]
    formative=[r["score"] for r in results if r["kind"]=="formatif"]
    if formative:
        score=round(mean(formative[-3:]),2); basis=f"Rerata {min(3,len(formative))} formatif terakhir"
    elif diagnostic:
        score=diagnostic[-1]; basis="Diagnostik terakhir"
    else: return dict(level="Belum dinilai",score=None,basis="Belum ada bukti")
    return dict(level=determine_level(score),score=score,basis=basis)
