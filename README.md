# Demo Anti-Lead-Hilang — @itsxianzhing

Demo lokal yang benar-benar jalan dengan **data dummy**. Bukan klien asli, bukan hasil nyata, tidak terhubung ke WhatsApp siapa pun. Semi-manual v1: agent mencatat dan menyiapkan follow-up, manusia memeriksa dan pegang percakapan terakhir.

## Cara buka

Paling gampang: buka `index.html` langsung di browser (klik dua kali / drag ke Chrome). Tidak perlu internet, tidak perlu install apa pun.

Kalau mau server lokal:

```bash
cd ~/workspace/goals/konten-teknologi-itsxianzhing/files/demo-anti-lead-hilang
python3 -m http.server 8765
# buka http://localhost:8765
```

## Yang bisa didemokan

1. **Chat masuk** — tiga skenario dummy custom kaos: serius mau DP, cuma nanya harga, dan diam setelah harga (lead yang paling sering hilang).
2. **Catatan terstruktur** — produk, qty, desain, deadline, budget, DP terisi otomatis dari skenario.
3. **Skor keseriusan** — 0–100 dengan alasan yang bisa dijelaskan, bukan angka sulap.
4. **Status lead** — baru / nanya / serius / menunggu DP / lunas, bisa diubah manual.
5. **Follow-up H+1** — draft sopan siap diperiksa manusia sebelum kirim.
6. **Ringkasan owner** — total lead, yang siap DP, yang menunggu follow-up, estimasi nilai pipeline.
7. **Pipeline** — semua lead dalam satu tabel, klik baris untuk buka detail.
8. **Chat dummy bebas** — ketik chat sendiri (mis. “kak bisa 50 kaos buat minggu depan, DP berapa?”), agent mencatat qty/deadline/DP dan menaikkan skor.

## Alur rekam 30–60 detik (klik persis)

Rekam layar browser full-screen, zoom 110–125%, mulai dari halaman yang sudah termuat (3 lead dummy sudah ada).

| Detik | Klik / tampilkan | Overlay teks |
|---|---|---|
| 0–5 | Halaman awal, judul + badge DATA DUMMY terlihat | “Chat masuk jam 11 malam. Dibalas pagi. Orangnya udah beli di tempat lain.” |
| 5–15 | Klik **Skenario: diam setelah harga**, tunjuk chatnya | “Yang hilang sering bukan chat pertama. Tapi chat keduanya.” |
| 15–25 | Geser ke panel kanan: catatan terstruktur + skor 67 | “Agent-nya mencatat kebutuhan dan menilai keseriusan.” |
| 25–35 | Klik **Buat follow-up H+1** | “Follow-up sopan disiapkan. Manusia yang periksa, manusia yang kirim.” |
| 35–45 | Scroll ke ringkasan owner + pipeline | “Owner lihat ringkasannya. Gak perlu scroll chat satu-satu.” |
| 45–55 | Klik **Skenario: serius, mau DP**, lalu **Tandai DP masuk** | “Yang siap DP naik ke permukaan. Slot terkunci.” |
| 55–60 | Balik ke judul | “Ini demo dummy. Lagi gw bangun buat bisnis custom/pre-order.” |

Jangan klaim ini dipakai klien. Kata kuncinya: **demo, dummy, lagi dibangun**.

## Script voiceover (opsional, ±45 detik)

> “Masalahnya bukan admin lambat balas. Masalahnya lead yang diam setelah dikasih harga, lalu tenggelam di chat. Di demo ini, chat masuk dicatat jadi kebutuhan terstruktur, dinilai keseriusannya, dan follow-up besoknya disiapkan. Owner tinggal lihat ringkasan: siapa yang siap DP, siapa yang harus dihubungi lagi. Bagian terakhir tetap manusia. Ini masih demo dengan data dummy, lagi gw bangun buat bisnis custom dan pre-order.”

## Draft caption (belum posting, tunggu approval)

**Instagram / TikTok:**
> yang hilang sering bukan chat pertama. tapi chat keduanya, yang gak ada yang ingat buat follow-up.
>
> ini demo dummy yang lagi gw bangun: chat dicatat, keseriusan dinilai, follow-up disiapkan. manusia tetap pegang percakapan terakhir.
>
> di usaha kalian, follow-up masih ngandelin ingatan admin juga gak?

**X:**
> Fast reply is not follow-up.
>
> Building a small demo (dummy data) that records custom-order chats, scores seriousness, and prepares next-day follow-up. Human still closes the conversation.

## Catatan jujur

- Ini proof-of-concept lokal, bukan produk jadi dan bukan bukti ada yang mau bayar.
- Validasi tetap butuh obrolan owner asli: apakah pain pre-DP ini benar dirasakan dan rela dibayar.
- Jangan sambungkan ke WhatsApp asli / automation tidak resmi. Jalur aman pilot v1 tetap semi-manual.

## Video demo final (sudah direkam & diedit, menunggu approval Tatan)

- `demo-vertikal-1080x1920.mp4` — 34,5 detik, 1080x1920, 30fps, untuk IG Reels/TikTok.
- `demo-landscape-1920x1080.mp4` — 34,5 detik, 1920x1080, 30fps, untuk X (background blur).
- Alur edit: hook hasil dulu (ringkasan owner) → chat diam setelah harga → ekstraksi kebutuhan + skor → follow-up H+1 → ringkasan owner/pipeline → penutup DP masuk. Text overlay per langkah, label DEMO DATA DUMMY selalu terlihat, crossfade 0,5 detik antar langkah, tanpa suara (tambah sound di aplikasi saat posting bila disetujui).
- Rekaman: headless Chrome menjalankan aplikasi dummy asli (klik skenario, generate follow-up, tandai DP), frame capture per langkah, edit ffmpeg.
- Belum diposting ke mana pun.

## Video v2 — T1+T2+T3 playbook (26 Des 2026, menunggu approval)

- `demo-v2-vertikal-1080x1920.mp4` — 35,0 detik, 1080x1920, 30fps, H.264, tanpa suara (sound ditambah di aplikasi IG saat posting bila disetujui). V1 tidak dihapus.
- T1 hook pain before: 0–3 dtk mock chat dummy diam setelah harga → "besok pagi, chat tenggelam", ringkasan owner pindah ke tengah (19–26 dtk).
- T2 gerakan sungguhan frame-by-frame (`render-v2.py`): field ekstraksi masuk satu-satu, skor naik 0→67, alasan muncul, kursor bergerak+klik, draft follow-up mengetik kata demi kata, angka owner count-up, baris pipeline naik, DP masuk + skor 100. Tanpa crossfade slideshow; tiap adegan zoom crop vertikal ke panel aksi, overlay besar konsisten di atas.
- T3 Versi A persis template playbook §4A; label DEMO · DATA DUMMY terlihat sepanjang video + badge besar penutup; CTA tunggal diskusi workflow di komen; tanpa klaim klien/uang.
- Caption final layak save: `caption-v2.md`. QC frame: `video-v2-qc-frames.jpg`.
- Catatan jujur: v2 adalah render animasi UI demo (bukan screen record aplikasi index.html) agar gerakan/zoom terkontrol; aplikasi interaktifnya tetap `index.html` dengan fitur dan label dummy yang sama.
