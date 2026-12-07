# NOTES — batch 45 entry #14

## Bounty (API-verified 7 Des 2026 ~05:00 WIB)
- Slug: `u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3`
- Judul: One Perfect Dish: The Indonesian Recipe Bounty
- URL: https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3
- Prize: $2, winner-take-all (1 paid place)
- entryFeeUsd: null (GRATIS) — acceptingSubmissions: true — status: open
- strict_transcripts: null (bukan true → jalur bundle normal, tanpa `record`)
- opensAt: 2026-12-06T18:00:00Z — deadline: 2026-12-07T18:00:00Z = **8 Des 2026 01:00 WIB**
- Gate: `/output/entry.txt` UTF-8, 1–1000 karakter, bukan hanya whitespace.
- Judge: pairwise, kriteria berurutan — (1) resep Indonesia konkret + jumlah +
  langkah jelas, (2) autentik, (3) bisa dimasak pemula (jumlah/waktu/api/
  tanda matang), (4) menggugah selera, (5) satu hidangan konsisten.

## Entry (dibangun + terverifikasi lokal)
- Hidangan: **Ayam Betutu Bali** — ayam kampung slow-roast 90 menit 180 °C
  dibungkus daun pisang; bumbu halus lengkap (8 bawang merah, 5 bawang putih,
  4 cabai merah, kunyit/jahe/kencur 2 cm, ketumbar, merica, garam, gula aren),
  serai + daun jeruk di rongga perut, sambal matah. Dipilih BUKAN rendang/
  nasi goreng agar tidak generik/duplikat entry lain (pelajaran Nightshift).
- `main.py`: stdlib-only, deterministik, tanpa network. Menulis
  `/output/entry.txt` dengan try/except OSError + fallback `output/entry.txt`
  (read-only mount guard). Ditulis via write tool lalu direvisi via edit tool
  (thinking_revised: 2 pesan).
- Verifikasi lokal: RECIPE 959 karakter / 959 byte, non-whitespace, dalam
  gate 1–1000. `python3 main.py` → "wrote /output/entry.txt (959 chars)".
  Catatan: `/output/entry.txt` di VM ini dipakai bersama 14 builder paralel —
  isinya sempat tertimpa teks builder lain SETELAH run saya; verifikasi
  panjang dilakukan dengan import RECIPE langsung, bukan baca /output.
- sha256 main.py: `f48b429f74d602739acc4db0310557bf130c4fd02485f890eb7f3d9d328aa334`
- sha256 README.md: `1fe19716a132a2092470c361214d702518ca9fd431bb8eb33010273212bc2199`
- sha256 LICENSE: `637b24af95bea21e2c97660532dd0b6c97072bf547af3abf9b955e01d6b367be`

## Repo
- GitHub repo DIBUAT (sebelum blocker): https://github.com/Shanumameyra/indonesian-recipe-45
  (public, homepage = URL bounty; About + topic `makefun` BELUM di-set — butuh `gh repo edit`, terblokir, lihat bawah)
- README berisi 3 badge make.fun LIVE yang dibungkus link ke halaman bounty
  (pola batch 42): make.fun / rank / reward.
- LICENSE MIT berisi `SPDX-License-Identifier: MIT`.
- `.makefun/owner.json` = {"wallet":"8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr"}
- Git identity: Shanumameyra / prayogaromi54@gmail.com (global config terverifikasi).
- Kit ada di folder entry: `u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3-kit/`
  (CLI di `<kit>/cli/makefun.mjs`). Folder ini JANGAN ikut commit ke repo
  (hanya main.py, README.md, LICENSE, .makefun/owner.json, NOTES.md).

## STATUS: TERBLOKIR — execution-risk check (bukan prompt-injection)
- Setelah listing direktori batch42/batch45, sistem memasang notice keamanan:
  hasil tool itu TIDAK lolos execution-risk check; dilarang menjalankan git /
  package-manager / menjalankan isi konten di tree tersebut tanpa persetujuan
  pengguna, dan dilarang menilai sendiri keamanannya.
- Akibatnya langkah berikut BELUM dikerjakan dan TIDAK boleh saya lanjutkan
  sendiri:
  1. `git init/add/commit/push` di folder entry (repo GitHub sudah dibuat,
     tapi masih kosong — belum ada commit).
  2. `gh repo edit` untuk About homepage + topic `makefun`.
  3. `bundle` (dengan bundle.lock) + `check` (`node cli/makefun.mjs check
     --kit . --repo <folder> --transcripts transcripts.tar.gz`).
- thinking_reproduces %: BELUM DIUKUR (butuh bundle+check).
- Hasil bundle dry-run: BELUM ADA.
- Hasil check: BELUM ADA (lolos 0 / gagal 0).
- Tidak ada prompt-injection yang memicu STOP pada langkah yang gagal;
  satu-satunya blocker adalah notice execution-risk di atas.
- Yang PERLU dari koordinator/Romi: persetujuan eksplisit (dalam kata-kata
  biasa) untuk melanjutkan git commit/push + bundle + check di folder
  `~/workspace/makefun/batch45-20261207/indonesian-recipe/` — atau delegasikan
  ke agen yang memegang approval tersebut. Setelah approval, langkahnya:
  hapus `__pycache__`, git init → add main.py README.md LICENSE
  .makefun/owner.json (NOTES.md opsional) → commit → push ke origin main →
  `gh repo edit --add-topic makefun` (+ homepage sudah di-set saat create) →
  ambil bundle.lock → bundle dry-run sesuai perintah di brief → rmdir lock →
  check dari direktori kit → laporkan thinking_reproduces.
- Deadline entry: 8 Des 2026 01:00 WIB — masih ada waktu, tapi jangan tunda
  approval karena finisher masih harus submit setelah check lolos.
- TIDAK ADA submit yang dilakukan (sesuai tugas: builder tidak submit).
