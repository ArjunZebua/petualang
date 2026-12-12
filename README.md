# Petualangan Latifah

Platformer HTML5 dengan 12 map yang langsung bisa dimainkan di browser, di HP maupun laptop. Bantu Latifah, gadis berjilbab, melompat, menginjak musuh, mengumpulkan kristal biru, dan masuk ke gerbang matahari di ujung tiap map.

**Main sekarang:** https://latifah-games.vercel.app/ (cadangan: https://arjunzebua.github.io/petualang/)

## Kontrol

| Tombol | Aksi |
| --- | --- |
| ← → atau A D | Jalan |
| Spasi, ↑ atau W | Lompat (tahan untuk lompat lebih tinggi) |
| X | Lempar bola api (biji matahari membuatnya bisa 3 sekaligus) |
| Enter | Mulai, pilih map |
| ← → ↑ ↓ (di layar pilih map) | Pindah map |
| P atau Esc | Jeda |
| M | Suara nyala/mati |

Di HP dan tablet, tombol sentuh muncul di bawah layar game. Ketuk kartu map untuk langsung main. Tombol **Layar penuh** membuat game memenuhi layar dan menyesuaikan ukurannya, termasuk di iPhone.

## Isi game

- **12 map di 5 dunia:** padang bunga, gua kristal, pulau awan, lembah salju, dan gurun senja, makin ke belakang makin sulit
- **Layar pilih map:** semua map bisa langsung dipilih, map yang sudah tamat diberi tanda centang
- **Tingkat kesulitan:** Mudah (5 nyawa, 4 hati, musuh sedikit dan lambat), Normal, dan Susah (2 nyawa, 2 hati, musuh cepat, tanpa lentera). Ganti dengan Tab atau ketuk pilihannya di layar pilih map
- **Bintang 1–3 per map:** tamatkan map, kumpulkan 70% kristal, dan jangan kehilangan nyawa
- **Sepatu awan:** power-up lompat ganda di salah satu peti bintang tiap map
- **Musik latar** yang berbeda untuk tiap dunia, dibuat dengan kode
- **Tampilan 3D:** blok dan tanah bertepi tiga dimensi, bayangan, dan latar berlapis
- **Musuh:** slime dan lebah bisa diinjak; landak berduri hanya bisa dikalahkan dengan bola api
- **Peti bintang:** sundul dari bawah untuk kristal, hati, atau biji matahari
- **Lentera** sebagai titik simpan, papan bergerak, duri, dan bata yang bisa dihancurkan
- 3 hati per nyawa, 3 nyawa, nyawa tambahan setiap 100 kristal, dan rekor skor tersimpan di browser

## Menjalankan sendiri

Buka `index.html` langsung di browser. Tidak perlu instalasi atau proses build.

## Teknologi

Satu file HTML dengan JavaScript dan Canvas 2D. Semua gambar dan efek suara dibuat lewat kode (Web Audio API), tanpa aset dari luar kecuali font dari Google Fonts.
