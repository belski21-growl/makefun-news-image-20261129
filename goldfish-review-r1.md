# Goldfish review r1 — news-image-20261129

**Skill:** makefun-goldfish-review v1.0.0.
**Reviewer:** Goldfish (penilai independen). **Tanggal:** 29 Nov 2026 ~11:15 WIB.
**Entry:** `entries/news-image-20261129/entry.png` — 216.134 byte, 1024×1024, sha256 `ff225bfdf963b734f2769142fea4a24e9b36abb11ad62cb6c195b762dce0958a` (cocok dengan build-log fix round; r1 backup `ef1ef372…` di /tmp).
**Metode:** penuh (review pertama untuk slug ini; bukan re-review). Gambar dilihat langsung full-size + crop hero/peta + downscale 300px; artefak top rank dilihat langsung: rank 1 calm-raven, rank 3 hwang-steven, rank 25 agam-purnama, rank 50 rainaaprilia, rank 100 miftzaphonk (gradien), plus rank 1–2 lama (gime22). `top10-analysis.md` dibaca penuh termasuk § Selera Juri. Verifikasi faktual independen via web untuk 2 klaim hero (lihat § Verifikasi).
**Keterbatasan:** (1) Check kit BELUM dijalankan untuk entry ini (submissions.md: "belum repo/bundle/check/submit") — reproduces / priced / check 11/11 TIDAK ADA angkanya; Goldfish tidak me-re-run check. Gerbang G baru lengkap setelah check lolos. (2) Board masih berjalan (3.266 submission, garis hadiah dari board ~11:00 WIB bisa bergeser). (3) Tidak ada data duel per pasangan (rounds API kosong) — pairwise hanya dari W-D-L leaderboard. (4) Verifikasi faktual independen hanya spot-check 2 klaim hero + angka strip konsensus; 40 cerita tidak diverifikasi satu per satu.

## VERDICT

**LAYAK SUBMIT**

Tidak ada blocker. Entry ini secara struktur berada di kelompok top-50 (pola rank 2 gime22 + breadth 40 + aparat lengkap + Spanyol #1 setelah fix), dan fix tukar urutan hero sudah terverifikasi visual. NAMUN — estimasi jujur di bawah ambang CHASE (top-50 ~20%, di bawah 30%): ini verdict "layak submit sebagai ronde 1" (kuota tersisa 40 ronde, strategi submit-cepat), BUKAN klaim entry ini favorit hadiah. Keputusan submit vs rebuild edisi malam ada di tangan user/koordinator dengan angka di bawah ini. Per aturan 28 Nov ~15:22: bila rebuild dilakukan dan re-review masih <30%, STOP — jangan submit, jangan rebuild kedua tanpa keputusan user baru.

## Blocker

Tidak ada (B0 — nihil).

## Major

- **M1 — Hero #2 Hormuz paling lemah dari ketiganya (craft, tampang).** Crop hero: tanker = balok-balok warna datar di atas garis-garis laut + matahari + 2 ranjau; terbaca sebagai pictogram, bukan scene. Rank 3 punya tanker terbakar malam berlapis (api + pantulan + langit gelap); rank 1 punya siluet tanker sederhana tapi bentuk kapalnya jelas. Hero kita setara rank 1, jauh di bawah rank 3. Perbaikan: gambar ulang hero #2 dengan teknik berlapis (lambung kapal berbentuk, api/asap, pantulan di air, gradasi langit malam) — BUKAN nambah elemen.
- **M2 — Pin peta menumpuk/overlap di Eropa.** Crop bawah: pin 1–5 berdesakan dan saling menyentuh di sekitar Eropa; nomor pin kecil sulit dibedakan sekilas. Rank 1/3 menyebar pin bernomor dengan bersih. Perbaikan: geser pin Eropa (jitter + leader line tipis) atau perkecil pin + beri halo putih supaya nomor terbaca.
- **M3 — Timeline 4 slot, paling tipis di kelompok top.** Rank 50 punya 8 slot; rank 1/3 punya strip timeline yang lebih kaya. Perbaikan: tambah ke 6–8 slot (mis. hasil Taiwan 28 Nov malam, pembukaan bursa Asia, dsb.) tanpa menambah tinggi strip.
- **M4 — Mini #6 (Kyiv deret titik), #9 (LA garis seismograf), #11 (Vienna balok abu-abu) pictogram murni.** Bukan blocker — rank 1 membuktikan mini-ikon tidak dihukum keras — tapi ketiganya adalah panel paling kosong di halaman; rank 3 punya scene kecil beneran di tiap mini. Perbaikan (bila ada ronde art): beri tiap mini satu latar/scene minimal (langit, bangunan, tanah) dengan teknik yang sama seperti hero.

## Minor

- **m1 — Afrika cuma 1 cerita** (perahu Canary Islands) — sama dengan rank 50, batas bawah rentang top; bukan 0, bukan blocker.
- **m2 — Klaim universal DATE CHECK longgar secara ketat.** Kotak berbunyi "Every story here happened, or was first reported, on Sunday 29 November 2026" sementara 5+ cerita ber-tag 28 NOV (Kunar, Taiwan, LA quake, Macy's, Myanmar). Secara ketat, cerita Sabtu itu dilaporkan Sabtu, bukan Minggu. TAPI ini konvensi yang sama dipakai rank 1 dan rank 3, dan entry kita JUSTRU lebih jujur karena tag 28 NOV-nya terlihat di tiap panel + DATE CHECK menyebut pengecualian. Bukan blocker; jangan ubah klaimnya (mengubahnya malah menyimpang dari konvensi top rank). Catatan kejujuran: tag tanggal itulah yang menyelamatkan klaim ini.
- **m3 — Region bar: WORLD 5 + AFRICA 1 terlihat tipis di masthead** — kosmetik, tidak mengubah apa pun.
- **m4 — Hero #1 Spanyol: kotak suara = balok besar warna bendera, gedung parlemen siluet datar.** Rapi dan terbaca, setara rank 1; di bawah rank 3 (parlemen senja berlapis). Bukan prioritas perbaikan.

## Tabel verifikasi per item

| # | Item | Status | Bukti singkat |
|---|---|---|---|
| 1 | File entry cocok (sha + ukuran + 1024) | ✅ LOLOS | sha ff225bfd…, 216.134 byte, decode 1024×1024 (build-log + baca langsung) |
| 2 | top10-analysis.md ada + dibaca isinya | ✅ LOLOS | Lengkap + § Selera Juri (gradien, pairwise, craft per scene, news judgment, dimensi) |
| 3 | Hero #1 Spanyol (fix tukar urutan) | ✅ LOLOS | Full-size: Spanyol #1 kiri, Hormuz #2 tengah, Taiwan #3 kanan; sub-dek ikut urutan baru |
| 4 | Hero #3 Taiwan (data-viz) | ✅ LOLOS | 62% YES + bar + 7,43M vs 4,56M — hero terbaik entry, setara top rank |
| 5 | Hero #2 Hormuz | ⚠️ LOLOS DENGAN CATATAN | Terbaca, tanpa overlap; tapi pictogram (M1) |
| 6 | Panel sekunder 10 | ⚠️ LOLOS DENGAN CATATAN | Campuran scene + pictogram; #6/#9/#11 paling lemah (M4) |
| 7 | Peta + pin | ⚠️ LOLOS DENGAN CATATAN | Ada, pin 1–13; menumpuk di Eropa (M2) |
| 8 | Timeline UTC | ⚠️ LOLOS DENGAN CATATAN | Ada, 4 slot — paling tipis (M3) |
| 9 | Strip 6 angka | ✅ LOLOS | 38.7M / 7.434.677 / 113 / 10-110 / 5.0 / $13,1 miliar — semua angka konsensus top entry |
| 10 | DATE CHECK + date-tag semua cerita | ✅ LOLOS | Kotak eksplisit + pengecualian + koreksi 113 vs 1.246; tag 29/28 NOV di semua 40 cerita (pembeda unik) |
| 11 | Breadth 40 cerita / 7 region | ✅ LOLOS | 9+9+7+7+1+2+5 = 40, rekonsiliasi eksak; di atas top (35–38) |
| 12 | Region bar / hierarki / palet | ✅ LOLOS | Krem + serif, masthead raksasa → hero → panel → ALSO → peta → DATE CHECK; dalam pola pemenang 9/10 |
| 13 | Keterbacaan ~300px | ✅ LOLOS | Downscale 300px: masthead + struktur + hero terbaca; setara rank 1/3 (teks isi tentu tak terbaca di 300px — sama di semua broadsheet padat) |
| 14 | Fakta hero Spanyol | ✅ LOLOS | Verifikasi independen: pemilu 29 Nov 2026, 350 kursi, 176 mayoritas, 38.728.356 pemilih terdaftar (Wikipedia/Al Jazeera) |
| 15 | Fakta hero Taiwan | ✅ LOLOS | Verifikasi independen: KMT 11 / DPP 10 / 1 independen; referendum 7.434.677 ya vs 4.557.768 tidak = 61,99% ≈ 62% (CEC via asdtw/razonysaber) |
| 16 | Label sumber + HOW SURE | ✅ LOLOS | TODAY/REPORTED/CLAIM/OFFICIAL/ONGOING di 13 cerita bergambar; sumber di ALSO |
| 17 | Tanpa overlap/teks terpotong | ✅ LOLOS | 0 overflow warning (build-log); cek visual full + crop: bersih |
| 18 | Check kit (reproduces/priced/11-11) | ❌ BELUM ADA | Belum dijalankan (submissions.md). BUKAN vonis gagal — gerbang G belum lengkap; koordinator wajib check sebelum lapor siap-submit |
| 19 | Klaim universal DATE CHECK | ⚠️ LOLOS DENGAN CATATAN | Longgar ketat (m2) tapi sesuai konvensi rank 1/3 + diselamatkan date-tag |

## Perbandingan vs ronde sebelumnya

Review pertama untuk slug ini — tidak ada blocker/major lama. Fix tukar urutan hero (build-log ~11:10 WIB) TERVERIFIKASI visual: Spanyol #1, Hormuz #2, Taiwan #3; pin peta 1↔2 ditukar; sub-dek diurut ulang; tidak ada teks/data lain berubah; tidak ada regresi terlihat (tetangga hero tidak bergeser, 0 overflow).

## Estimasi rank/peluang (JUJUR, tidak digelembungkan)

**Kalibrasi — dibaca dulu:** estimasi Goldfish untuk news-image pernah meleset ~595x ke arah optimis (ni26 v3: est 20–40 → aktual 17.851) dan 5,4x (heist). Dua titik kalibrasi optimis berturut-turut tercatat; gerbang kalibrasi 3x BELUM terpicu (status per 28 Nov), jadi estimasi ini masih boleh jadi gerbang — tapi angka di bawah ini sengaja DITEKAN sebagai koreksi atas bias optimis itu. Estimasi ini adalah LANTAI (membandingkan dengan top-3, tidak memodelkan lapangan klon): lapangan 3.266 entri, puluhan klon pola yang sama, garis hadiah masih bisa naik saat judging lanjut.

| Ukuran | Nilai |
|---|---|
| Rank (range) | **100–400** |
| Rank paling mungkin (sentral) | **~200** |
| Peluang top-50 | **~20%** (range 10–30%) |
| Peluang top-10 | **~2%** (range 0–5%) |

**Alasan per angka:**
- **Rank ~200, bukan ~50:** entry ini klon yang bagus dari pola rank 2 (989.200), tapi di lapangan 3.266 entri ada puluhan klon pola yang sama; yang memisahkan rank 1 dari rank 50 cuma 0,59% skor — noise judging + kekuatan lawan di 12 duel mendominasi. Craft kita setara rank 1 (ikon datar menang) tapi di bawah rank 3 (teknik berlapis); peta + timeline + mini pictogram adalah kekurangan yang terlihat oleh juri di duel head-to-head lawan klon yang lebih rapi.
- **Top-50 ~20% (di bawah ambang CHASE 30%):** syarat top-50 adalah menang duel lawan klon-klon setara; keunggulan kita (breadth 40, date-tag unik) adalah sinyal yang terlihat, tapi rank 50 membuktikan juri tidak menghukum kekurangan faktual dan rank 25 membuktikan sport-hero pun ditoleransi — artinya keunggulan jujur kita tidak dikonversi jadi skor setinggi yang diklaim analisis. 20% = "punya peluang nyata, bukan favorit".
- **Top-10 ~2%:** butuh skor ~988.020; butuh mengalahkan klon-klon dengan scene lebih kaya (rank 3) DAN yang hierarkinya lebih bersih (rank 1) — entry ini tidak mengungguli keduanya di dimensi mana pun kecuali breadth/date-tag, dan selisihnya terlalu tipis untuk 12 duel.

## Rekomendasi

**Satu ronde perbaikan paling berdampak (bila rebuild): edisi malam (night edition) + teknik art, bukan tambal.** Kompilasi ulang malam 29 Nov dengan hasil pemilu Spanyol (angka kursi riil) + berita siang AS, DAN gambar ulang hero #2 Hormuz + mini #6/#9/#11 dengan TEKNIK berlapis (shading, bayangan, tekstur, kedalaman) — bukan nambah elemen. Itu satu-satunya perubahan yang menyentuh dua hal sekaligus: kebaruan (hasil Spanyol = cerita paling dicari juri malam ini) dan craft (kelemahan tampang terbesar vs rank 3).
**Yang JANGAN diubah:** urutan hero Spanyol #1 (sudah benar), hero #3 Taiwan (terbaik), DATE CHECK + date-tag (pembeda), strip 6 angka, hierarki/palet krem+serif, klaim universal DATE CHECK (m2 — konvensi top rank).

## Yang TIDAK diverifikasi ulang

Angka check (belum ada — lihat item 18); 38 dari 40 cerita selain 2 klaim hero (hanya spot-check); interaksi (bukan game); skor/rank entry sendiri (belum submit, tidak ada).

## Daftar perubahan peningkat estimasi (WAJIB — berurutan prioritas)

Aturan pakai (user 28 Nov ~15:22): bila estimasi di bawah ambang CHASE, koordinator TIDAK menambal entry yang sama — ia REBUILD FRESH dari daftar ini, dan SEBELUM rebuild ia bertanya ke Goldfish dulu perubahan mana yang paling menaikkan estimasi. Estimasi awal: rank ~200, top-50 ~20%, top-10 ~2%.

1. **Edisi malam: hasil pemilu Spanyol riil + berita siang AS (riset + render ulang penuh).**
   (a) Perubahan: kompilasi ulang ~malam 29 Nov WIB — ganti hero #1 dari "right tipped to win" (polling) menjadi hasil kursi riil per partai + tambah 2–4 cerita siang AS/Eropa yang terverifikasi; footer jam kompilasi diupdate. Pola top entry: semua top entry early edition; yang pertama membawa hasil Spanyol punya kebaruan yang tidak dimiliki siapa pun di board pagi.
   (b) Efek yang diharapkan: rank ~120–250, top-50 ~30–35%.
   (c) Syarat top-50 ≥30%: perubahan ini SAJA (dengan asumsi hasil Spanyol disajikan sebagai data-viz hero, bukan teks) diperkirakan cukup menyentuh ambang. Syarat top-10: TIDAK cukup sendirian — butuh + butir 2.
2. **Gambar ulang hero #2 Hormuz dengan teknik berlapis (shading/api/pantulan/gradasi langit).**
   (a) Perubahan: hero #2 saja — lambung kapal berbentuk + api/asap + pantulan di air + langit malam gradasi, mengikuti teknik rank 3 hwang-steven (tanker terbakar malam). BUKAN nambah elemen/scene baru.
   (b) Efek yang diharapkan (setelah butir 1): rank ~80–200, top-50 ~35–40%.
   (c) Syarat top-50 ≥30%: butir 1 + butir 2 bersama. Syarat top-10: masih butuh + butir 3.
3. **Perbaiki peta (pin Eropa di-jitter + halo putih) + timeline 4 → 8 slot.**
   (a) Perubahan: pin 1–5 Eropa digeser dengan leader line tipis + halo putih; timeline tambah 4 slot (hasil Taiwan malam, bursa Asia buka, dsb.). Pola: rank 1/3 (pin bersih) + rank 50 (timeline 8 slot).
   (b) Efek yang diharapkan (setelah butir 1+2): rank ~60–150, top-50 ~40–45%.
   (c) Syarat top-50 ≥30%: tercapai di butir 1+2; butir 3 mengokohkannya. Syarat top-10: butir 1+2+3 bersama pun baru membawa ke ~5–8% top-10 — top-10 butuh JUGA butir 4 (atau keberuntungan duel).
4. **Scene-kan mini #6/#9/#11 (latar minimal berlapis, teknik sama seperti hero).**
   (a) Perubahan: tiap mini pictogram diberi satu latar/scene minimal (Kyiv: langit + bangunan; LA: jalanan + bangunan; Vienna: gedung + langit) dengan shading — mengikuti rank 3 yang tiap mininya scene kecil beneran.
   (b) Efek yang diharapkan (setelah butir 1–3): rank ~50–120, top-50 ~45–50%, top-10 ~5–8%.
   (c) Syarat top-50 ≥30%: sudah tercapai jauh sebelum butir ini. Syarat top-10: keempat butir bersama + duel yang menguntungkan; tanpa butir 4, top-10 tetap ≤~3%.
5. **(Opsional, murah) Tambah 1–2 cerita Afrika terverifikasi 29 Nov bila ada; region Afrika 1 → 2–3.**
   (a) Perubahan: ganti 1–2 item ALSO terlemah dengan cerita Afrika 29 Nov (bila terverifikasi; bila tidak ada, JANGAN dipaksakan).
   (b) Efek yang diharapkan: kecil (+0–5 poin top-50); hanya menghilangkan catatan "Afrika tipis".
   (c) Syarat top-50 ≥30% / top-10: TIDAK menentukan — jangan jadikan prioritas; kerjakan hanya bila butir 1–4 sudah jalan.

**Catatan kalibrasi untuk koordinator:** estimasi di atas sudah ditekan mengingat miss ni26 v3 (~595x). Bila rebuild + re-review masih <30% top-50 → STOP, lapor user, jangan submit, jangan rebuild kedua tanpa keputusan user baru.
