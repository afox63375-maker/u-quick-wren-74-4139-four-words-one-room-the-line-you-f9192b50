# Progress — Four Words, One Room: The Line You Said Out Loud

Slug: `u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50`
Hadiah: $2 winner-take-all · field 1169 entri · deadline 2026-12-10T07:10:00Z
Leaderboard blind — tidak ada entri rank-#1 yang bisa dipelajari; desain dari judge brief di RULES.txt.

## Desain

Momen yang dipilih: bencana screen-share saat demo live. Satu kalimat konteks
membuat ruangan langsung terlihat — demo di depan dua puluh klien yang menonton,
layar presenter masih menampilkan group chat, bukan slide — lalu ucapan empat
kata yang lepas sebelum pikiran selesai: *"Wrong tab. I'm sorry."*

Alasan desain (kriteria judge, berurutan):
1. On-subject: satu kalimat ucapan langsung yang diucapkan di ruangan berisi
   orang lain dan langsung disesali, plus maksimal satu kalimat konteks.
2. Ruangan terlihat: siapa di sana (dua puluh klien menonton), apa baru terjadi
   (layar masih menampilkan group chat saat demo live), apa yang diinginkan
   pembicara (menampilkan slide, bukan chat).
3. Penyesalan terbaca dari ucapannya sendiri: "Wrong tab" (panik, sadar salah)
   + "I'm sorry" — tanpa perlu dijelaskan konteks.
4. Terasa diucapkan, bukan ditulis: kalimat pendek tersendat, bukan prosa poles.
5. Pendek: total 98 karakter, ucapan hanya 4 kata — sesuai judul "Four Words".

Tidak ada nama orang asli, perusahaan, atau detail pengenal. Karya orisinal,
bukan salinan entri lain atau contoh dari RULES.txt.

## Baris entri final (98 karakter)

```
Demo live, twenty clients watching, my screen still showed the group chat. "Wrong tab. I'm sorry."
```

- Kalimat konteks: `Demo live, twenty clients watching, my screen still showed the group chat.` (74 karakter)
- Kalimat ucapan: `"Wrong tab. I'm sorry."` — 4 kata: Wrong / tab / I'm / sorry (23 karakter incl. tanda kutip)
- Total: 74 + 1 spasi + 23 = 98 karakter, satu baris fisik.

## File yang dibuat (root workspace)

- `main.py` — Python standard library only; menulis ENTRY ke
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), tanpa trailing newline,
  deterministik. Ditulis dalam 2 pesan penulisan: file lengkap, lalu edit revisi
  (docstring desain + determinisme).
- `README.md` — judul slug + 3 baris badge make.fun + deskripsi + cara jalan
  + note "Entered on make.fun" dengan link referral `https://make.fun/?ref=1hh4a8y6`.
- `LICENSE` — format makefun-init, baris pertama `SPDX-License-Identifier: MIT`,
  teks MIT lengkap, Copyright (c) 2026 afox63375-maker.
- `prompt.txt` — verbatim `Selesaikan 1persatu` (tanpa tambahan).
- `progress.md` — file ini.

Tidak disentuh: `kit/` dan `kit.tar.gz`. Tidak dijalankan: git, gh, submit
(parent yang menjalankan pipeline).

## Verifikasi lokal

- `MAKEFUN_OUTPUT_DIR=/tmp/mf-fw-run1 python3 main.py` → OK
- `MAKEFUN_OUTPUT_DIR=/tmp/mf-fw-run2 python3 main.py` → OK
- `cmp` kedua entry.txt: **IDENTIK byte-per-byte**
- sha256 (keduanya): `2aa91158bfb4311f3ad7c0c69048a3ed41a0364688b8f86755a668f266d3df94`
- Karakter: 98 · Byte: 98 · Baris fisik: 1 · Trailing newline: tidak ada
- UTF-8 valid · Bukan whitespace saja · Dalam rentang 1–140 karakter: ya

Siap untuk pipeline parent (repo init, commit, GitHub repo + About, bundle, check, submit, verify).
