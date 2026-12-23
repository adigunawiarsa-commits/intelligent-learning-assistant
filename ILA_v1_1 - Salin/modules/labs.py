"""Contoh visual interaktif dengan dataset sintetis. Tidak memerlukan API."""
from statistics import mean,median,stdev
from math import exp,sqrt,pi
import streamlit as st
import pandas as pd
def show(lab):
    if lab=="types":
        st.dataframe(pd.DataFrame({"Variabel":["Jenis sekolah","Kepuasan (1–5)","Suhu °C","Durasi (menit)"],"Skala":["Nominal","Ordinal","Interval","Rasio"],"Contoh":["Negeri","Puas","26","15"]}),hide_index=True)
    elif lab=="frequency":
        scores=[52,58,62,65,65,68,71,74,75,76,82,84,88,91,96]
        width=st.selectbox("Lebar kelas",[5,10,20],index=1)
        counts={}
        for v in scores:
            b=(v//width)*width; key=f"{b}–{b+width-1}"; counts[key]=counts.get(key,0)+1
        df=pd.DataFrame({"Kelas":list(counts),"Frekuensi":list(counts.values())})
        df["Relatif (%)"]=df["Frekuensi"]/len(scores)*100
        df["Kumulatif"]=df["Frekuensi"].cumsum()
        st.bar_chart(df.set_index("Kelas")["Frekuensi"]); st.dataframe(df,hide_index=True)
        st.caption("Diagram frekuensi kelas; lebar kelas sama, bukan plot kontinu.")
    elif lab in ("center","spread","quantile"):
        extreme=st.slider("Ubah nilai terakhir",10,100,20)
        values=[2,4,6,8,10,12,extreme]
        values.sort()
        q1,q3=values[1],values[5] # h=p(n+1), n=7
        a,b,c=st.columns(3)
        if lab=="center":
            a.metric("Mean",f"{mean(values):.2f}"); b.metric("Median",f"{median(values):g}")
            c.metric("Jumlah data",len(values))
        elif lab=="spread":
            a.metric("Jangkauan",max(values)-min(values)); b.metric("Varians sampel",f"{stdev(values)**2:.2f}");c.metric("SD sampel",f"{stdev(values):.2f}")
        else:
            a.metric("Q1",q1); b.metric("Q3",q3); c.metric("IQR",q3-q1)
        st.bar_chart(pd.DataFrame({"Urutan":range(1,8),"Nilai":values}).set_index("Urutan"))
        st.caption(f"Data sintetis terurut: {values}")
    elif lab=="normal":
        mu=st.slider("Mean μ",50,90,70); sd=st.slider("Simpangan baku σ",2,15,5)
        xs=[mu+i*sd/20 for i in range(-80,81)]
        ys=[exp(-.5*((x-mu)/sd)**2)/(sd*sqrt(2*pi)) for x in xs]
        st.line_chart(pd.DataFrame({"x":xs,"Densitas":ys}).set_index("x"))
        st.write(f"Rentang sekitar 95% teoritis: {mu-2*sd} hingga {mu+2*sd}. Luas kurva total 1.")
    elif lab=="probability":
        p=st.slider("Peluang sukses per percobaan (%)",0,100,50)/100
        n=st.slider("Jumlah percobaan independen",1,8,3)
        from math import comb
        ys=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
        st.bar_chart(pd.DataFrame({"Sukses":range(n+1),"Peluang":ys}).set_index("Sukses"))
        st.write(f"Peluang semua sukses = {p**n:.4f}.")
    elif lab=="interpretation":
        b=st.slider("Kemiringan model", -5,5,3); x=st.slider("Nilai x",1,10,4)
        st.line_chart(pd.DataFrame({"x":range(1,11),"Prediksi":[50+b*i for i in range(1,11)]}).set_index("x"))
        st.metric("Prediksi ŷ",50+b*x); st.caption("Model ilustratif, bukan hasil regresi empiris.")
