# Discord App Access

Membuat kedua aplikasi desktop Discord dapat digunakan dengan NVDA: aplikasi baru (Phoenix) dan yang lama. Berfungsi di semua bahasa Discord. Membutuhkan NVDA 2025.1 atau yang lebih baru.

## Dua cara menggunakan Discord

Tekan NVDA+alt+n di Discord untuk berpindah di antara keduanya kapan saja; NVDA menyebutkan mana yang aktif. Pilihan ini tetap tersimpan setelah NVDA dimulai ulang.

- Cara add-on (aktif secara default): mode penelusuran, seperti pada halaman web, dengan semua peningkatan di bawah ini.
- Cara bawaan Discord: add-on tidak membuat halaman. Anda bergerak dengan tombol Discord sendiri (Tab, tombol panah, F6), dan semua tombol Discord diteruskan ke Discord, seperti Q, R atau E pada sebuah pesan.

Pilihan yang sama ada di pengaturan NVDA, kategori Discord App Access: “Gunakan mode penelusuran di Discord”.

## Tombol

Tombol-tombol ini hanya berfungsi di Discord. Tombol dapat diubah di Input gestures NVDA, kategori Discord.

- NVDA+F5: baca ulang seluruh jendela (aplikasi baru).
- NVDA+F7: daftar judul, tautan, tombol, dan elemen lain (aplikasi baru).
- Escape: tutup dialog yang sedang dibuka; di kolom pesan, kembali ke mode penelusuran.
- Ctrl+End: di daftar pesan, pergi ke pesan terakhir.
- Applications atau Shift+F10: menu elemen yang sedang aktif; pada kata yang salah eja, koreksinya.
- NVDA+alt+f: daftar kesalahan ejaan di kolom pesan.
- NVDA+alt+p: di saluran suara, ucapkan ping; ditekan dua kali, juga rata-rata dan kehilangan paket.
- Ctrl+Shift+M dan Ctrl+Shift+D: tombol Discord untuk mikrofon dan suara; NVDA menyebutkan apa yang berubah.
- Ctrl+6: buka server ke-6, pada keyboard yang tombol ini menghasilkan "-" (AZERTY Prancis).
- NVDA+alt+m: kembali ke opsi menu terakhir (aplikasi lama).
- NVDA+alt+r: simpan laporan anonim tentang elemen saat ini.
- NVDA+alt+n: beralih antara cara add-on dan cara bawaan Discord (mode penelusuran aktif atau nonaktif).

## Pengaturan

Di pengaturan NVDA, kategori Discord App Access memiliki tiga opsi:

- Gunakan mode penelusuran di Discord (aktif secara default). Saat nonaktif, add-on tidak membuat halaman: Anda memakai akses keyboard bawaan Discord (Tab, tombol panah, F6), dan semua tombol Discord diteruskan ke Discord, seperti Q, R atau E pada sebuah pesan. NVDA+alt+n melakukan hal yang sama.
- Periksa pembaruan di GitHub sekali sehari (tidak ditampilkan jika add-on berasal dari Add-on Store).
- Tawarkan juga versi pra-rilis (nonaktif secara default; tidak ditampilkan jika add-on berasal dari Add-on Store). Versi pra-rilis adalah versi uji coba yang diterbitkan di GitHub sebelum versi resmi. Versi ini kurang teruji dan mungkin memiliki lebih banyak bug daripada versi stabil.

## Aplikasi baru

- Akses keyboard bawaan Discord berfungsi: F6 berpindah antar areanya, Tab antar elemen. Add-on menambahkan mode penelusuran di atasnya, seperti pada aplikasi lama.
- Di jendela Discord (pesan yang disematkan, kotak masuk), pesan di bawah kursor NVDA diarahkan mouse-nya, sehingga tombol yang hanya muncul di bawah mouse, seperti "Lompat", dapat dijangkau. Discord harus berada di latar depan.
- Mode penelusuran bekerja seperti di halaman web: tombol panah, tombol navigasi cepat (H untuk pesan, D untuk wilayah, B untuk tombol, K untuk tautan, E untuk kolom edit, I untuk item daftar), Enter untuk mengaktifkan.
- Halaman mengikuti Discord dengan sendirinya: pesan baru, pergantian saluran.
- Saat Anda berganti saluran, fokus pindah ke kolom pesan; di tempat Anda tidak dapat menulis, kursor pindah ke pesan terakhir.
- Pesan lama dimuat saat Anda mencapai bagian atas saluran; daftar panjang (teman, anggota) dimuat saat Anda mencapai ujungnya.
- Enter pada server atau pesan langsung akan membukanya; pada kategori saluran, melipat atau membukanya.
- Kata yang salah eja memainkan suara kesalahan NVDA saat Anda mengetik.
- Mikrofon dan suara adalah sakelar: tekan X untuk menjangkaunya.
- Koma dan Shift+koma melompat ke akhir atau awal daftar atau pesan.
- Jika Discord macet, NVDA memberitahukannya alih-alih ikut macet.

## Aplikasi lama

- Menu konteks dibaca seluruhnya; pada penggeser volume pengguna, kiri dan kanan mengubah volume, atas dan bawah berpindah di dalam menu.
- Daftar server beralih ke mode fokus dengan sendirinya.
- Saat Anda berganti saluran, fokus pindah ke kolom pesan, bukan ke daftar anggota.

## Pembaruan

Sekali sehari, add-on memeriksa GitHub untuk versi baru dan bertanya sebelum memasangnya. Jika “Tawarkan juga versi pra-rilis” dicentang, add-on juga menawarkan versi uji coba dan menyebutkannya dalam pertanyaannya. Versi pra-rilis kurang teruji dan mungkin memiliki lebih banyak bug daripada versi stabil. Tidak ada pemeriksaan jika dipasang dari Add-on Store: Store yang memperbaruinya.

## Melaporkan masalah

Tekan NVDA+alt+r pada elemen tempat masalah terjadi. Laporan disimpan di `%APPDATA%\nvda\discordAppAccess-reports`. Laporan ini anonim: nama orang, server, dan kanal, pesan, serta angka diganti dengan kode netral (m1, m2, 0) sebelum berkas disimpan. Kirim dengan deskripsi ke [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Pertanyaan, ide, dan masukan dipersilakan di [diskusi](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Lisensi

GNU General Public License version 2. Pembuat: Naxedim.
