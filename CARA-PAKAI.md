# Cara pakai AfterThought (untuk pemula)

Tidak perlu bisa coding. Cukup **Obsidian** (aplikasi catatan gratis) dan **AI yang biasa kamu pakai** (ChatGPT, Claude, Gemini, …).

## Idenya dalam satu kalimat
Kamu **ngobrol atau mencatat**, AI yang **merapikan**, kamu tinggal **baca ringkasannya**.

```
Ngobrol dengan AI / catat cepat   →   00 Inbox   →   AI merapikan   →   Sessions · Ideas · Projects · Recaps
```

## Cocok untuk apa?
Untuk siapa saja yang sering ngobrol dengan AI atau punya banyak pikiran yang tercecer, bukan cuma orang teknik.

| Situasi sehari-hari | Yang kamu lakukan | Yang kamu dapat |
|---|---|---|
| Tanya ChatGPT soal menu makan seminggu dan daftar belanja | Ketik `save` di akhir chat, tempel ke Inbox | Note **Sesi** berisi menu dan daftar belanja yang bisa dibuka lagi kapan saja |
| Rencana liburan keluarga: tujuan, budget, itinerary, dibahas berkali-kali | Brainstorming seperti biasa tiap ada ide baru | Halaman **Project** "Liburan" yang mengumpulkan semua keputusan dan hal yang belum diputuskan |
| Ide tiba-tiba di jalan: "jualan kue kering pas Lebaran" | Catat satu kalimat di HP | Note **Ide** yang otomatis tersambung kalau ide itu muncul lagi minggu depan |
| Usaha kecil (warung, olshop, katering): harga, promo, supplier | Diskusikan dengan AI, `save` tiap selesai | Keputusan & pertanyaan usaha terkumpul di satu **Project** |
| Anak, sekolah, kesehatan keluarga: tanya AI soal jadwal imunisasi atau cara belajar | `save` hasil obrolannya | Catatan rapi per tema, mudah dicari lagi |
| Belajar hal baru: bahasa, resep, berkebun, investasi | Tanya-jawab dengan AI | **Topik** yang tumbuh sendiri dan menautkan semua catatan terkait |
| "Bulan lalu aku mikirin apa aja ya?" | Tidak perlu apa-apa | **Recap mingguan/bulanan**: tema, ide yang berulang, ide yang terlupakan |
| Jurnal atau curhatan pribadi | Tulis sendiri di `60 Personal` | AI hanya membaca untuk konteks, tidak pernah mengubah |

## Setup sekali (15 menit)
**A. Vault**
1. **Install Obsidian** di komputer dan HP (obsidian.md).
2. Buka halaman GitHub AfterThought → tombol hijau **"Code"** → **Download ZIP** → ekstrak. Hasilnya folder `afterthought-main`; ganti namanya, misalnya `SecondBrain`.
3. **Pindahkan folder itu ke tempat yang tersinkron** ke HP:
   - iPhone + Mac → Finder › iCloud Drive › **Obsidian** (folder ini muncul setelah Obsidian dibuka sekali di iPhone).
   - Android / Windows → Obsidian Sync, Google Drive, OneDrive, … (lihat `_System/Setup/Sync options.md`).
4. Di Obsidian komputer: **Open folder as vault** → pilih folder itu. Tampilan awalnya graph (setiap titik = satu catatan). **Vault baru masih kosong, jadi graph-nya juga kosong**; titik-titik berwarna muncul setelah sesi pertamamu disimpan.
5. Di Obsidian HP: buka vault yang sama (iPhone: otomatis muncul di daftar vault iCloud).
6. (Opsional) Rapikan file bawaan GitHub. Aman dihapus: `README.md`, `HOW-TO-USE.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE`, folder `docs` dan `.github`. Simpan panduan ini kalau masih perlu. **Jangan hapus** `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `_System` dan `scripts`, karena AI membutuhkannya.

**B. AI chat (ChatGPT, Gemini, Claude.ai)**

AI chat **tidak bisa menulis langsung ke vault**. Ia hanya bisa merangkum chat jadi teks Markdown; kamu yang menempelkannya ke Obsidian. Supaya cukup ketik `save`:
1. Salin teks ini (boleh diubah nanti; salinannya juga ada di `_System/Setup/Phone capture.md`):

```
When I write only "save", summarize our conversation as an Obsidian markdown note in the language we used:
frontmatter (source: ai, type: session, created: today YYYY-MM-DD, via: <your model>, tags: 3-6 lowercase tags, projects: ["[[Name]]"]),
then "# <short title>" and sections: Context, Key Points, Decisions, Ideas Raised ([[Idea title]] — one line each), Open Questions, Next Steps (- [ ] tasks).
If no project fits, leave projects empty. Concise bullets, no invented facts, mark guesses "(AI assumption)". Output only the markdown in one code block.
```

2. Tempel ke:
   - **ChatGPT:** Settings › Personalization › **Custom instructions**.
   - **Gemini:** Settings › **Saved info** (atau buat **Gem** khusus dan tempel di instruksinya).
   - **Claude.ai:** buat **Project**, tempel di *Project instructions*, lalu brainstorming di dalam project itu.
3. Tes: ketik `save` di chat mana saja. Balasannya harus berupa catatan yang diawali `---`.

## Kenalan dengan AI (5 menit, sekali saja)
Supaya AI tidak generik, biarkan ia mengenalmu dulu. Buka AI yang bisa membuka folder vault (Claude Code, Claude desktop app, Codex, Cursor, Gemini CLI, …) lalu bilang **"kenalan dulu"** (atau "onboarding"; di Claude Code: `/brain onboarding`).
- AI bertanya satu per satu: **nama panggilan & bahasa, pekerjaan, project yang sedang dikerjakan, area hidup yang mau dicatat, dan vault ini untuk apa**. Lalu beberapa pertanyaan opsional sekaligus: AI yang dipakai, seberapa sering merapikan, orang yang sering muncul (nama & peran saja), topik yang tidak boleh disentuh AI, gaya ringkasan. Semua boleh dilewati.
- AI **tidak** menanyakan alamat, nomor HP, email, tanggal lahir, data keuangan, atau nomor identitas.
- Kamu melihat hasilnya dulu; baru disimpan ke `_System/Profile.md` setelah kamu setuju. Project yang kamu sebut langsung dibuatkan halamannya, jadi graph tidak kosong.
- Setelah itu semua catatan memakai bahasamu, gayamu, dan tersambung ke project yang benar.
- **Tetap terbaru:** kalau di sebuah sesi muncul project baru atau orang baru, AI menawarkan satu baris di akhir, mis. *"Usulan profil: tambah project X. Simpan?"* Profil hanya berubah kalau kamu bilang ya. Kamu juga boleh mengedit `Profile.md` sendiri kapan saja.

## Tes pertama (5 menit)
Setelah setup, coba sekali dari awal sampai akhir:
1. Ngobrol sebentar dengan AI chat-mu tentang apa saja, misalnya rencana akhir pekan.
2. Ketik **`save`**, salin hasilnya, lalu tempel ke note baru di Obsidian (masuk ke `00 Inbox`).
3. Di komputer, minta AI yang bisa membuka folder vault: **"proses inbox"** (lihat bagian *Merapikan* di bawah).
4. Buka graph lagi: sekarang ada titik biru (sesi) dan mungkin kuning (ide). Selesai, vault-mu sudah jalan.

## Pemakaian harian
**Dengan ChatGPT / Gemini / Claude.ai (manual, ±30 detik):**
1. Brainstorming dengan AI seperti biasa.
2. Di akhir, ketik **`save`**. AI membalas dengan satu catatan Markdown.
3. Tekan tombol **Copy** di bawah balasan AI.
4. Buka Obsidian → **note baru** (otomatis masuk `00 Inbox`) → **tempel**. Beri judul apa saja; nanti AI yang merapikan.
5. (Opsional, iPhone) Shortcut "Send to Inbox" (lihat `_System/Setup/Phone capture.md`) membuat langkah 3–4 jadi satu ketukan Share.

**Dengan Claude desktop app (otomatis):** hubungkan folder vault ke chat, lalu bilang **"simpan sesi ini"**. Claude langsung menulis catatannya ke vault, tanpa copy-paste. Bisa dilanjutkan dari HP selama komputer menyala dan app-nya terbuka.

Ide cepat tanpa AI? Buka Obsidian, note baru, ketik, selesai.

## Merapikan (sehari atau seminggu sekali)
> **Penting:** HP saja tidak cukup. Catatan yang kamu tempel masuk ke `00 Inbox` dan menumpuk di sana sampai ada AI **yang punya akses ke folder vault di komputer** yang merapikannya (Claude desktop app, Claude Code, Codex, Cursor, Gemini CLI, LLM lokal…). HP untuk mencatat, komputer untuk merapikan. Tanpa itu, pakai cara unggah manual di bawah.

Harus ada yang membaca Inbox lalu memilahnya. Pilih salah satu:
- **Paling mudah:** AI yang bisa membuka folder (Claude Code, Codex, Cursor, Gemini CLI). Buka di folder vault, bilang **"process inbox"**. Untuk ringkasan bilang **"weekly recap"**.
- **Claude desktop app:** hubungkan folder vault, lalu bilang **"simpan sesi ini"** atau **"proses inbox"** di chat. Chat yang sama bisa dilanjutkan dari HP, tapi hanya selama komputer menyala dan app-nya terbuka.
- **Otomatis:** jadwalkan (lihat `_System/Setup/AI compatibility.md`), lalu lupakan.
- **Tidak punya AI seperti itu?** Unggah note Inbox + `AGENTS.md` ke ChatGPT/Claude, minta: *"Proses catatan ini sesuai AGENTS.md dan berikan file-filenya."* Tempel hasilnya ke folder yang sesuai.

## Membaca vault AfterThought-mu
- **Graph** (tampilan awal): warna menunjukkan jenis — biru sesi, kuning ide (oranye = validated, krem = tidur/dibuang), hijau project (hijau tua = keputusan/pertanyaan, hijau muda = kandidat), oranye recap, ungu topik, abu-abu inbox, pink pribadi. Titik makin besar = makin banyak sambungannya.
- **`_System/Index.md`**: daftar semua ide dan project, masing-masing dengan ringkasan satu baris.
- **`50 Recaps`**: mulai dari sini kalau ingin gambaran besarnya.
- Klik `[[link]]` mana pun untuk pindah antar catatan.

## Aturan emas
- Jangan sibuk merapikan, cukup catat. AI yang memilah.
- Tulisan pribadi taruh di `60 Personal`.
- Penasaran apa yang diubah AI? Lihat `_System/AI Log.md`.
- Tidak ada yang dihapus; yang lama dipindah ke `99 Archive`.

## Tanya jawab
**Harus bayar?** Obsidian gratis. Versi gratis AI cukup untuk mulai; jadwal otomatis butuh AI versi desktop.
**Datanya aman?** Catatan tetap di folder milikmu. AI cloud melihat apa yang kamu berikan; untuk hal sensitif pakai model lokal (Ollama/LM Studio).
**Layout-nya berantakan.** Tutup Obsidian lalu jalankan `python3 scripts/default-layout.py`, atau abaikan saja, catatanmu aman.
