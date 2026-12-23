# Intelligent Learning Assistant (ILA) v1.1 — Statistika Dasar

Pengembangan dari v1.0 untuk proyek Magister Teknologi Pendidikan. Fokus v1.1 adalah kualitas konten, model pembelajaran ICARE, laboratorium visual dan bank soal. Arsitektur tetap Streamlit + Python modular + SQLite + AI provider adapter. Tidak perlu XAMPP. Tidak perlu server atau API key untuk mode demo.

## Mulai di Windows
1. Ekstrak ZIP ke folder baru, misalnya D:\Project\ILA_v1_1. Jangan timpa proyek v1.0 yang lama.
2. Buka CMD dan periksa Python: `py -3.12 --version`.
   Jika tidak ditemukan dan memakai Python Install Manager, jalankan `py install 3.12` lalu periksa ulang. Atau instal Python 3.12 dari https://www.python.org/.
3. Klik dua kali **install_windows.bat**. Gunakan koneksi internet untuk menginstal dependensi. Installer akan membuat .venv dan menyalin .env.example jika .env belum ada.
4. Klik dua kali **run_windows.bat**. Buka http://127.0.0.1:8501. Biarkan terminal tetap terbuka.
5. Pilih profil sintetis dan modul; ikuti diagnostik → materi ICARE → chatbot → formatif → sumatif → dashboard.
6. Opsional: klik **test_windows.bat** untuk uji otomatis.

Jika port 8501 terpakai, dari CMD di folder proyek jalankan:
    .venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502

Instalasi manual CMD (di direktori yang berisi app.py):
    py -3.12 -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt
    copy .env.example .env
    .venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1

Jangan menimpa .env bila sudah dikonfigurasi. Jangan bagikan API key.

## Alur pembelajaran dan cakupan
| Modul | Tujuan utama | Rujukan halaman tercetak |
|---|---|---|
| M01 | Konsep dasar, tipe data, skala | Bab 1, 1–9 |
| M02 | Penyajian data, distribusi frekuensi | Bab 1, 9–15; Bab 2, 17–30 |
| M03 | Mean, median, modus, mean tertimbang | Bab 3, 31–41 |
| M04 | Kuartil, desil, persentil dan IQR | Bab 4, 48–49; Bab 5, 63–66; desil/interpolasi pengayaan |
| M05 | Jangkauan, varians dan SD | Bab 4, 43–57 |
| M06 | Bentuk distribusi, normal, z-score | Bab 5, 59–69; Bab 8, 106–109 |
| M07 | Peluang, pencacahan, binomial | Bab 7, 83–102; Bab 8, 103–106 |
| M08 | Interpretasi data, korelasi dan regresi sederhana | Bab 6, 71–81; Bab 14, 209–228; integrasi Bab 1–5 |

ICARE: Introduction (tujuan/diagnostik), Connection (kasus kontekstual), Application (konsep, contoh bertahap, lab dan aktivitas), Reflection (pertanyaan refleksi dan formatif), Extension (tindak lanjut dan sumatif). Menu asesmen dan chatbot tersedia terpisah. Refleksi dan koneksi bersifat latihan sesi saja, tidak direkam dalam database.

Setiap modul berisi 3–4 subtopik, contoh kontekstual, kasus terselesaikan, miskonsepsi, aktivitas dan panduan berbeda untuk Dasar/Menengah/Lanjut, serta laboratorium (M01 tabel klasifikasi; M02–M08 simulasi/grafik). Materi inti tetap sama untuk semua level, sedangkan aktivitas, panduan dan prompt tutor berbeda. Soal tiap bentuk mengandung 2 dasar, 2 menengah, 1 lanjut sebagai label desain; tingkat kesulitan belum diuji empiris dan belum dipilih secara adaptif. 5 soal diagnostik, 5 formatif, 5 sumatif per modul; total 120 soal. Kunci dan pembahasan ditampilkan setelah pengiriman. Soal berbeda antar bentuk, tetapi belum disetarakan secara empiris.

Profil per modul: skor diagnostik terakhir sebelum formatif; rata-rata hingga tiga hasil formatif terakhir setelah ada formatif. Batas skor <60 dasar, 60–<80 menengah, ≥80 lanjut. Sumatif tidak mengubah profil. Semua batas merupakan usulan. Nilai pada modul lain tidak mencampur skor modul aktif. Dashboard memperlihatkan bukti penguasaan per modul dan ringkasan topik berdasarkan seluruh percobaan.

## Rujukan dan hak penggunaan
Pandriadi, Van Harling, V. N., Wahab, A., Vaulina, S., Sutjiningtyas, S., Ningsih, E. K., Setyono, B. D. H., Rizqi, V., Harisuddin, M. I., Gaffar, S., Yuniarti, T., Rahmawati, A., Faujiyah, F., & Mudawanah, S. (2023). *Statistika dasar*. Widina Media Utama. ISBN 978-623-459-752-3. Cetakan pertama, Oktober 2023.

Materi disintesis/parafrasa dari buku yang diunggah. Contoh, dataset, simulasi dan soal ditulis baru, tidak menyalin latihan buku. Nomor halaman mengacu pada halaman cetak, bukan nomor PDF; Bab 1 dimulai pada halaman PDF ke-10. Buku asli tidak disertakan dalam ZIP untuk menghindari pendistribusian ulang. Detail notasi dan penyajian diklarifikasi secara pedagogis, mis. IQR vs semi-IQR, definisi kurtosis, dan konvensi persentil. Lihat SUMBER_DAN_KISI_KISI.md. Konten belum divalidasi ahli.

## Pilihan chatbot
Default `AI_PROVIDER=demo`: pencarian kata kunci di modul aktif, respons aturan, tanpa API. Tidak menggunakan LLM.

Ollama (lokal):
- Instal https://ollama.com/download/windows, jalankan `ollama pull qwen2.5:3b`, lalu `ollama run qwen2.5:3b`.
- Edit .env: AI_PROVIDER=ollama, OLLAMA_MODEL=qwen2.5:3b, OLLAMA_URL=http://127.0.0.1:11434.
- Restart ILA. Model lokal memerlukan RAM, disk, dan komputasi. Model dapat diganti sesuai kompatibilitas/lisensi.

Gemini (cloud):
- Buat API key melalui https://aistudio.google.com/ menggunakan akun pengembang dewasa.
- Periksa kuota, model tersedia, privasi, biaya, usia dan ketentuan; jangan gunakan data nyata atau data anak.
- Edit .env dengan AI_PROVIDER=gemini, GEMINI_API_KEY=key Anda sendiri, GEMINI_MODEL=nama model tersedia. Restart ILA.
- Pada halaman chatbot, beri persetujuan pertanyaan sintetis dikirim ke penyedia eksternal.
- Kegagalan provider menghasilkan fallback demo lokal, bukan berpindah otomatis ke cloud lain.

## Deployment demo online (opsional)
Folder sudah tidak mengunci port/address dalam .streamlit/config.toml. Untuk lokal, run_windows.bat mengikat server ke localhost. Gunakan distribusi baru, jangan unggah .env, .venv, database *.db, __pycache__, atau secrets asli. Repository GitHub sebaiknya private pada uji awal. Deploy app.py dengan Python 3.12 di https://share.streamlit.io/. Default server tanpa .env adalah ILA_DEMO_SCOPE=session sehingga ID demo diacak per sesi; jangan mengaktifkan local pada hosting bersama.
Secrets (TOML): AI_PROVIDER="demo" dan ILA_DEMO_SCOPE="session". Jika menguji Gemini secara terbatas, tambahkan GEMINI_API_KEY dan GEMINI_MODEL di Secrets, bukan kode; aktifkan pembatasan akses dan kuota di penyedia. Mode online belum diuji langsung. SQLite cloud tidak dijamin bertahan. Isolasi ID sesi bukan autentikasi produksi; pengguna tidak dapat memulihkan profil setelah sesi berakhir. Data sintetis dapat tetap berada di DB server; kelola retensi (hapus setelah demo). Jangan membuka layanan AI publik tanpa pengendalian akses/biaya.

## Struktur dan pengembangan
- app.py: UI Streamlit.
- modules/knowledge.py: pemuatan modul dan pencarian kata kunci; bukan vector RAG.
- knowledge_base/modules.json: isi, sumber buku, tujuan, contoh, aktivitas, lab; bank_soal.json: soal, kunci, pembahasan, label tingkat, rujukan.
- modules/assessment.py, adaptive.py, feedback.py, planner.py, analytics.py: logika yang tidak tergantung UI.
- modules/labs.py: lab visual Streamlit.
- modules/providers.py: kontrak generate(system, history, message).
- database/db.py: repository.
- plugins/registry.py: ruang ekspansi (registrasi eksplisit, bukan sandbox).
- tests/: tes otomatis.
Data v1.1 menggunakan database/ila_v11.db, tabel results_v11. Data v1.0 tidak diimpor karena skema dan indikator berbeda. Untuk menambah modul, tambah entri JSON dan soal dengan ID unik; daftar modul dibaca secara dinamis. Jika perlu lab baru, tambahkan handler. Untuk upgrade lebih lanjut, gunakan provider adapter, ganti retrieval dengan embedding, migrasi repository PostgreSQL dan autentikasi, atau bungkus modul dengan FastAPI. Struktur utama dipertahankan; migrasi tetap perlu pengujian.

## Pengujian dan batasan
Lihat HASIL_PENGUJIAN.md. Instalasi Windows dan deployment langsung belum diuji di lingkungan nyata. Uji provider memakai mock bukan API nyata. Mode demo cukup untuk mencoba seluruh alur. Tidak ada API key asli, tidak ada data peserta asli, tidak ada DB pra-isi. Target biaya layanan Rp0 dengan perangkat sendiri dan mode demo; biaya internet/listrik serta penggunaan layanan berbayar tidak termasuk. Pengujian AI, akurasi, bias, privasi, validitas butir dan efektivitas membutuhkan evaluasi lanjutan.

Jalankan tes: .venv\Scripts\python.exe -m unittest discover -s tests -v
