# Petualangan Latifah

Platformer HTML5 dengan 30 map di 7 dunia yang langsung bisa dimainkan di browser, di HP maupun laptop. Bantu Latifah, gadis pemberani berjilbab dan lucu, melompat, menginjak monster, mengumpulkan kristal biru, dan masuk ke gerbang matahari di ujung tiap map.

**Main sekarang:** https://latifah-games.vercel.app/ (cadangan: https://arjunzebua.github.io/petualang/)

## Unduh dan pasang

- **Pasang sebagai aplikasi:** buka situsnya, gulir ke bagian **Unduh game**, lalu tekan **Pasang aplikasi**. Di iPhone: buka di Safari, ketuk Bagikan, lalu pilih *Tambah ke Layar Utama*. Setelah dipasang, game bisa dimainkan tanpa internet.
- **APK Android:** tombol **Unduh APK Android** mengunduh `petualangan-latifah.apk` (sekitar 150 KB). Buka filenya di HP Android, izinkan pemasangan dari sumber ini jika diminta, lalu pasang. Game ada di dalam APK, jadi bisa dimainkan tanpa internet. APK dirakit dengan `python android/build.py` (butuh JDK 17 dan Android SDK).
- **Unduh file game:** tombol **Unduh file game** menyimpan satu file HTML yang bisa dibuka langsung di browser kapan saja.

## Kontrol

| Tombol | Aksi |
| --- | --- |
| ← → atau A D | Jalan |
| Spasi, ↑ atau W | Lompat (tahan untuk lompat lebih tinggi) |
| X | Lempar bola api (biji matahari membuatnya bisa 3 sekaligus) |
| Enter | Mulai, pilih map |
| ← → (di layar pilih map) | Pindah map |
| Q / E (di layar pilih map) | Ganti dunia |
| Tab (di layar pilih map) | Ganti tingkat kesulitan |
| Backspace | Kembali ke pilih map |
| P atau Esc | Jeda |
| M | Suara nyala/mati |

Di HP dan tablet, tombol sentuh muncul di bawah layar game. Tombol **Kembali** ada di bawah layar game dan di pojok kanan atas saat layar penuh.

## Isi game

- **30 map panjang di 7 dunia:** Padang, Hutan, Gurun, Gua, Salju, Langit, dan Gunung Api. Makin ke belakang makin panjang dan sulit
- **Pilih map dari gambar:** klik gambar map di halaman, atau pilih di layar game per dunia
- **Monster berbeda tiap dunia:** slime, katak, bunga peluru, jamur jalan, lebah, burung, kelelawar, pinguin, landak, kalajengking, dan bola magma
- **Medan bertingkat:** platform atas, terowongan, benteng batu, tiang di atas jurang, gua beratap batu, dan lava
- **Apel ajaib:** Latifah jadi besar. Kalau kena musuh ia cuma mengecil dan hatinya aman
- **Sepatu awan:** power-up lompat ganda di salah satu peti bintang tiap map
- **Tingkat kesulitan:**
  - Mudah: 5 nyawa, 4 hati, musuh sedikit dan lambat, 3 lentera
  - Normal: 3 nyawa, 3 hati, 2 lentera
  - Susah: 1 hati, musuh jauh lebih banyak dan cepat, tanpa peti hati, 1 lentera
- **Bintang 1–3 per map:** tamatkan map, kumpulkan 70% kristal, dan jangan kehilangan nyawa
- **Musik latar** yang berbeda untuk tiap dunia, dibuat dengan kode
- **Tampilan 3D:** blok dan tanah bertepi tiga dimensi, bayangan, dan latar berlapis

## Menjalankan sendiri

Buka `index.html` langsung di browser. Tidak perlu instalasi atau proses build.

## Teknologi

Satu file HTML dengan JavaScript dan Canvas 2D. Semua gambar, musik, dan efek suara dibuat lewat kode (Web Audio API), tanpa aset dari luar kecuali font dari Google Fonts.
