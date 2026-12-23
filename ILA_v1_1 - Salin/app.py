import uuid
import streamlit as st
import pandas as pd
import config
from database.db import init_db,save_result,get_results
from modules.adaptive import profile,LEVELS
from modules.assessment import load_questions,grade
from modules.feedback import generate_feedback
from modules.analytics import competency_summary
from modules.knowledge import load_modules,get_module
from modules.chatbot import ask
from modules.planner import learning_plan
from modules.labs import show

st.set_page_config(page_title="ILA · Statistika Dasar",page_icon="🎓",layout="wide")
init_db()
mods=load_modules(); ids=[m["id"] for m in mods]; titles={m["id"]:m["title"] for m in mods}
st.sidebar.title("ILA · Statistika")
st.sidebar.caption("Intelligent Learning Assistant | v1.1")
if "demo_uuid" not in st.session_state: st.session_state.demo_uuid=uuid.uuid4().hex
if config.DEMO_SCOPE=="local":
    label=st.sidebar.selectbox("Profil sintetis",["DEMO-001","DEMO-002","DEMO-003"])
    student=label
else:
    label="Demo sesi"; student="SESSION-"+st.session_state.demo_uuid
    st.sidebar.info("Profil terpisah per sesi; riwayat tidak dapat diakses ulang setelah sesi berakhir.")
module=st.sidebar.selectbox("Modul aktif",ids,format_func=lambda x:f"{x[1:]} · {titles[x]}")
page=st.sidebar.radio("Navigasi",["Beranda","Asesmen diagnostik","Materi ICARE","Chatbot","Asesmen formatif","Asesmen sumatif","Dashboard"])
m=get_module(module)
results=get_results(student,module); model=profile(results); level=model["level"]
st.sidebar.metric("Jalur modul",level); st.sidebar.caption(model["basis"])
st.sidebar.caption("Data sintetis saja · bukan sistem produksi")
if "messages" not in st.session_state: st.session_state.messages={}
if "latest" not in st.session_state: st.session_state.latest={}
ref="Pandriadi dkk. (2023), Statistika Dasar, "+m["reference"]

if page=="Beranda":
    st.title("Belajar Statistika Dasar bersama ILA")
    st.write("Pilih modul, kenali kemampuan awal, pelajari konsep, dan pantau kemajuan.")
    all_rows=get_results(student)
    seen=sum(bool([r for r in all_rows if r["module"]==x]) for x in ids)
    a,b,c=st.columns(3); a.metric("Modul tersedia",len(mods));b.metric("Modul pernah dinilai",seen);c.metric("Butir bank soal",120)
    st.subheader("Peta materi")
    for item in mods:
        mp=profile([r for r in all_rows if r["module"]==item["id"]])
        with st.expander(f'{item["id"][1:]} · {item["title"]} — {mp["level"]}'):
            for o in item["objectives"]: st.write("• "+o)
            st.caption("Pandriadi dkk. (2023): "+item["reference"])
    st.subheader("Rencana modul aktif")
    for step in learning_plan(module,level)["steps"]: st.write("• "+step)
    st.caption("Rujukan: Pandriadi dkk. (2023). Statistika Dasar. Widina Media Utama. ISBN 978-623-459-752-3.")

elif page.startswith("Asesmen"):
    kind=page.split()[-1]
    st.title(page+" · "+m["title"])
    st.caption("Kerjakan secara mandiri. Lima soal pilihan ganda. Skor 0–100.")
    if kind!="diagnostik" and not any(r["kind"]=="diagnostik" for r in results):
        st.info("Disarankan menyelesaikan diagnostik terlebih dahulu.")
    qs=load_questions(module,kind); answers={}
    key=(student,module,kind)
    with st.form(f"form_{student}_{module}_{kind}"):
        for i,q in enumerate(qs,1):
            answers[q["id"]]=st.radio(f'{i}. {q["question"]}',q["options"],index=None,
                key=f'{student}_{q["id"]}')
        submitted=st.form_submit_button("Kirim jawaban",type="primary")
    if submitted:
        try:
            score,details=grade(qs,answers)
            save_result(student,module,kind,score,details)
            st.session_state.latest[key]=(score,details)
            st.rerun()
        except ValueError as e: st.warning(str(e))
    if key in st.session_state.latest:
        score,details=st.session_state.latest[key]; fb=generate_feedback(score,details)
        st.metric("Skor percobaan terakhir",f"{score:g}/100")
        st.success(f"Jalur modul saat ini: {level}")
        st.write("**Tindak lanjut:** "+fb["strategy"]+" — "+fb["instruction"])
        st.write("**Topik ditinjau:** "+fb["review"])
        for d in details:
            with st.expander(("✓ " if d["correct"] else "✗ ")+d["question"]):
                st.write("Jawaban Anda:",d["selected"]); st.write("Kunci:",d["answer"]);st.write(d["feedback"])
                st.caption("Rujukan: "+d["reference"])
        st.caption("Soal tetap; efek latihan perlu diperhatikan. Sumatif dicatat terpisah dan tidak mengubah jalur adaptif.")
    st.caption(ref)

elif page=="Materi ICARE":
    st.title(m["title"])
    st.info(f"Jalur {level} · {LEVELS[level][0]} — {LEVELS[level][1]}")
    a,b,c,d,e=st.tabs(["Introduction","Connection","Application","Reflection","Extension"])
    with a:
        st.subheader("Tujuan pembelajaran")
        for o in m["objectives"]: st.write("• "+o)
        st.write("Awali dengan menu Asesmen diagnostik.")
    with b:
        st.subheader("Kasus kontekstual"); st.write(m["connection"])
        st.text_area("Hubungkan dengan pengalaman Anda (tidak disimpan ke database)",key=f"conn_{student}_{module}")
    with c:
        st.subheader("Konsep dan contoh")
        for i,s in enumerate(m["sections"],1):
            with st.expander(s["title"],expanded=True):
                st.write(s["concept"]);st.markdown("**Contoh:** "+s["example"]);st.caption(f'{module}-S{i} · {ref}')
        st.subheader("Contoh penyelesaian bertahap")
        st.write(m["worked_example"]["case"])
        for j,step in enumerate(m["worked_example"]["steps"],1): st.write(f"{j}. {step}")
        st.warning("Miskonsepsi umum: "+m["misconception"])
        st.info("Panduan sesuai jalur: "+m["guidance"].get(level,m["guidance"]["Dasar"]))
        st.subheader("Laboratorium statistika");show(m["lab"])
        st.subheader("Aktivitas adaptif");st.write(m["activities"].get(level,m["activities"]["Dasar"]))
        st.caption("Gunakan chatbot untuk meminta petunjuk, bukan jawaban tes.")
    with d:
        st.subheader("Refleksi"); st.write(m["reflection"])
        st.text_area("Tuliskan pemahaman Anda (hanya sesi)",key=f"reflect_{student}_{module}")
        st.write("Kerjakan asesmen formatif secara mandiri.")
    with e:
        st.subheader("Tindak lanjut"); st.write(LEVELS[level][1])
        st.write(m["activities"].get(level,m["activities"]["Dasar"]))
        st.write("Setelah siap, kerjakan asesmen sumatif dan tinjau dashboard.")
    st.caption(ref)

elif page=="Chatbot":
    st.title("Tutor ILA · "+m["title"])
    st.caption(f"Jalur: {level} | Provider: {config.AI_PROVIDER}")
    st.info("Mode demo menggunakan aturan, bukan AI generatif. Jangan masukkan data pribadi atau jawaban tes.")
    allow=True
    if config.AI_PROVIDER=="gemini":
        allow=st.checkbox("Saya menggunakan data sintetis dan memahami pesan dikirim ke API eksternal.",key="cloud_consent")
    msgkey=(student,module)
    messages=st.session_state.messages.setdefault(msgkey,[])
    if st.button("Bersihkan percakapan"):
        st.session_state.messages[msgkey]=[];st.rerun()
    for msg in messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if "mode" in msg: st.caption(msg["mode"]+" · Konteks: "+", ".join(msg["sources"]))
    question=st.chat_input("Tanyakan konsep pada modul aktif",max_chars=1500,disabled=not allow)
    if question and question.strip():
        history=[{"role":x["role"],"content":x["content"]} for x in messages[-6:]]
        messages.append(dict(role="user",content=question))
        with st.spinner("Menyiapkan bantuan..."): r=ask(question,level,module,config.AI_PROVIDER,history)
        messages.append(dict(role="assistant",content=r.text,mode=r.mode,sources=r.source_ids));st.rerun()
    st.caption(ref+" · Sumber konteks bukan verifikasi otomatis klaim model.")

elif page=="Dashboard":
    st.title("Dashboard perkembangan belajar")
    rows=get_results(student)
    summary=[]
    for x in mods:
        rr=[r for r in rows if r["module"]==x["id"]]; mp=profile(rr)
        sums=[r["score"] for r in rr if r["kind"]=="sumatif"]
        summary.append({"Modul":x["id"]+" · "+x["title"],"Skor profil":mp["score"],"Jalur":mp["level"],
                       "Sumatif terakhir":sums[-1] if sums else None,"Percobaan":len(rr)})
    a,b,c=st.columns(3);a.metric("Modul pernah dinilai",sum(s["Percobaan"]>0 for s in summary))
    b.metric("Jumlah asesmen",len(rows));c.metric("Jalur modul aktif",level)
    st.subheader("Peta kemajuan per modul"); st.dataframe(pd.DataFrame(summary),hide_index=True)
    st.subheader("Riwayat modul aktif")
    if not results: st.info("Belum ada data model aktif.")
    else:
        df=pd.DataFrame(results)
        st.line_chart(pd.DataFrame({"Percobaan":range(1,len(df)+1),"Skor":df["score"]}).set_index("Percobaan"))
        st.dataframe(df[["kind","score","created_at"]],hide_index=True)
        st.subheader("Bukti per topik");st.dataframe(pd.DataFrame(competency_summary(results)),hide_index=True)
    if rows:
        st.download_button("Unduh seluruh riwayat CSV",pd.DataFrame(rows)[["module","kind","score","created_at"]].to_csv(index=False).encode("utf-8-sig"),file_name="ILA_riwayat.csv",mime="text/csv")
    st.caption("Waktu UTC. Indikator berbasis skor latihan, bukan estimasi psikometrik atau bukti efektivitas.")
