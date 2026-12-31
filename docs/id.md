# Discord App Access

Membuat kedua aplikasi desktop Discord dapat digunakan dengan NVDA: aplikasi baru (Phoenix) dan yang lama. Berfungsi di semua bahasa Discord. Membutuhkan NVDA 2025.1 atau yang lebih baru.

## Dua cara menggunakan Discord

Di aplikasi baru, tekan NVDA+alt+n untuk berpindah di antara keduanya kapan saja; NVDA menyebutkan mana yang aktif. Pilihan ini tetap tersimpan setelah NVDA dimulai ulang.

- Cara add-on (aktif secara default): mode jelajah, seperti pada halaman web, dengan semua peningkatan di bawah ini.
- Cara bawaan Discord: add-on tidak membuat halaman. Anda bergerak dengan tombol Discord sendiri (Tab, tombol panah, F6), dan semua tombol Discord diteruskan ke Discord, seperti Q, R atau E pada sebuah pesan.

Pilihan yang sama ada di pengaturan NVDA, kategori Discord App Access: “Gunakan mode jelajah di aplikasi Discord baru”. Aplikasi lama sudah berupa halaman web: mode jelajah selalu dipertahankan, dan NVDA+spasi sudah cukup untuk memakai tombol Discord sendiri di sana.

## Tombol

Tombol-tombol ini hanya berfungsi di Discord. Tombol yang diawali NVDA+alt dapat diubah: saat berada di Discord, buka menu NVDA, Pilihan, Input gestures, kategori Discord.

- NVDA+F5: baca ulang seluruh jendela (aplikasi baru).
- NVDA+F7: daftar judul, tautan, tombol, dan elemen lain (aplikasi baru).
- Escape: tutup dialog yang sedang dibuka; di kolom pesan, kembali ke mode jelajah.
- Ctrl+End: di daftar pesan, pergi ke pesan terakhir.
- Applications atau Shift+F10: menu elemen yang sedang aktif; pada kata yang salah eja, koreksinya.
- NVDA+alt+f: daftar kesalahan ejaan di kolom pesan.
- NVDA+alt+p: di saluran suara, ucapkan ping; ditekan dua kali, juga rata-rata dan kehilangan paket (aplikasi baru).
- NVDA+alt+i: bacakan pesan terakhir, lalu pesan sebelumnya; NVDA+alt+o kembali ke arah pesan terakhir. Anda tetap di tempat, bahkan di tengah kalimat (aplikasi baru).
- NVDA+alt+a: bacakan pesan baru secara otomatis, atau hentikan (aplikasi baru).
- NVDA+alt+e: ucapkan siapa yang sedang mengetik (aplikasi baru).
- NVDA+alt+v: pasang penanda pada saluran atau server tempat Anda berada, atau hapus; NVDA+alt+d: daftar penanda; NVDA+alt+q dan NVDA+alt+w: penanda sebelumnya dan berikutnya (aplikasi baru, eksperimental, nonaktif secara default).
- Ctrl+Shift+M dan Ctrl+Shift+D: tombol Discord untuk mikrofon dan suara; NVDA menyebutkan apa yang berubah.
- Ctrl+6: buka server ke-6, pada keyboard yang tombol ini menghasilkan "-" (AZERTY Prancis).
- NVDA+alt+m: kembali ke opsi menu terakhir (aplikasi lama).
- NVDA+alt+r: simpan laporan anonim tentang elemen saat ini.
- NVDA+alt+n: beralih antara cara add-on dan cara bawaan Discord, mode jelajah aktif atau nonaktif (aplikasi baru).

## Pengaturan

Di pengaturan NVDA, kategori Discord App Access memiliki dua belas opsi dan dua tombol:

- Gunakan mode jelajah di aplikasi Discord baru (aktif secara default). Saat nonaktif, add-on tidak membuat halaman: Anda memakai akses keyboard bawaan Discord (Tab, tombol panah, F6), dan semua tombol Discord diteruskan ke Discord, seperti Q, R atau E pada sebuah pesan. NVDA+alt+n melakukan hal yang sama. Aplikasi lama tidak berubah.
- Fokus saat saluran dibuka (“Di kolom pesan” secara default): di kedua aplikasi. Di saluran tempat Anda tidak dapat menulis, pilihan pertama membacakan pesan terakhir.
- Bacakan otomatis pesan baru di kanal yang terbuka (nonaktif secara bawaan): NVDA mengucapkan penulis dan teks setiap pesan yang masuk, sementara Anda tetap di kolom pesan. Di kanal yang sangat aktif, NVDA sering berbicara. NVDA+alt+a melakukan hal yang sama.
- Umumkan pesan baru sebagai (Penulis dan teks secara bawaan): penulis dan teksnya, penulis saja, atau hanya suara pendek.
- Jumlah maksimum pesan baru yang dibacakan sekaligus (5 secara bawaan, dari 1 sampai 20): jika lebih banyak masuk bersamaan, NVDA menyebutkan jumlahnya, lalu hanya membacakan yang terakhir.
- Panjang pesan baru (Seluruh pesan secara bawaan): NVDA menghentikan pesan panjang setelah 100, 200, 500, atau 1000 karakter dan memberi tahu bahwa pesan dipotong. NVDA+alt+i selalu membacakan seluruh pesan.
- Waktu pesan (Saat membaca ulang pesan secara bawaan): tidak pernah diucapkan, diucapkan dengan NVDA+alt+i dan NVDA+alt+o, atau selalu diucapkan, juga saat pesan masuk.
- Umumkan siapa yang sedang mengetik di percakapan yang terbuka (aktif secara bawaan), seperti di aplikasi lama.
- Bahasa pemeriksa ejaan (Otomatis secara bawaan, bahasa NVDA): salah satu bahasa yang kamusnya dimiliki Windows.
- Gunakan penanda pada saluran dan server (eksperimental, nonaktif secara default): hanya aplikasi baru. Penanda menandai saluran atau server agar Anda dapat menemukannya lagi dengan cepat. Di daftar (NVDA+alt+d), Enter membuka penanda, bahkan di server lain, dan Delete menghapusnya. Daftar ini berbentuk pohon: setiap server, dengan salurannya di bawahnya. NVDA+alt+q dan NVDA+alt+w hanya memindahkan fokus, di antara penanda server yang terbuka. Saluran suara tidak pernah dimasuki: fokus pindah ke sana, dan Anda yang menekan Enter. Penanda hanya disimpan di komputer Anda.
- Periksa pembaruan di GitHub secara otomatis (tidak ditampilkan jika add-on berasal dari Add-on Store).
- Tawarkan juga versi prarilis (nonaktif secara default; tidak ditampilkan jika add-on berasal dari Add-on Store). Versi pra-rilis adalah versi uji coba yang diterbitkan di GitHub sebelum versi resmi. Versi ini kurang teruji dan mungkin memiliki lebih banyak bug daripada versi stabil.
- Periksa versi stabil, dan Periksa versi prarilis: dua tombol yang langsung mencari di GitHub (tidak ditampilkan jika add-on berasal dari Add-on Store).

## Aplikasi baru

- Akses keyboard bawaan Discord berfungsi: F6 berpindah antar areanya, Tab antar elemen. Add-on menambahkan mode jelajah di atasnya, seperti pada aplikasi lama.
- Di jendela Discord (pesan yang disematkan, kotak masuk), pesan di bawah kursor NVDA diarahkan mouse-nya, sehingga tombol yang hanya muncul di bawah mouse, seperti "Lompat", dapat dijangkau. Discord harus berada di latar depan.
- Mode jelajah bekerja seperti di halaman web: tombol panah, tombol navigasi cepat (H untuk pesan, D untuk wilayah, B untuk tombol, K untuk tautan, E untuk kolom edit, I untuk item daftar), Enter untuk mengaktifkan.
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
- Saat Anda berganti saluran, fokus pindah ke kolom pesan, bukan ke daftar anggota, dan mode jelajah tetap aktif: tekan Enter untuk menulis.

## Pembaruan

Setiap kali NVDA dimulai, lalu setiap 3 jam, add-on memeriksa GitHub untuk versi baru dan bertanya sebelum memasangnya: sekarang, besok, dalam 3 hari, atau dalam 7 hari. Menutup pertanyaan menundanya selama satu hari. Jika “Tawarkan juga versi prarilis” dicentang, add-on juga menawarkan versi uji coba dan menyebutkannya dalam pertanyaannya. Versi pra-rilis kurang teruji dan mungkin memiliki lebih banyak bug daripada versi stabil. Tidak ada pemeriksaan jika dipasang dari Add-on Store: Store yang memperbaruinya.

## Melaporkan masalah

Tekan NVDA+alt+r pada elemen tempat masalah terjadi. Laporan disimpan di `%APPDATA%\nvda\discordAppAccess-reports`. Laporan ini anonim: nama orang, server, dan kanal, pesan, serta angka diganti dengan kode netral (m1, m2, 0) sebelum berkas disimpan. Kirim dengan deskripsi ke [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues).

Pertanyaan, ide, dan masukan dipersilakan di [diskusi](https://github.com/Naxedim/DiscordAppAccess/discussions).

## Lisensi

GNU General Public License version 2. Pembuat: Naxedim.

## Catatan rilis

Versi terbaru ada di urutan pertama.

### 1.5.1

#### Baru

- Aplikasi baru: Anda memilih cara pesan baru diumumkan (penulis dan teks, penulis saja, atau suara), berapa banyak yang dibacakan sekaligus, dan seberapa panjang pesannya.
- Aplikasi baru: Anda memilih kapan waktu pesan diucapkan.
- Aplikasi baru: Anda memilih bahasa pemeriksa ejaan.
- Kedua aplikasi: Anda memilih ke mana fokus pindah saat saluran dibuka (kolom pesan, pesan terakhir, atau di tempat Discord meletakkannya).
- Aplikasi baru, eksperimental: penanda pada saluran dan server, agar cepat ditemukan lagi. Aktifkan di pengaturan.

#### Diperbaiki

- Aplikasi baru: kata yang salah eja lebih cepat diganti setelah Anda memilih koreksinya.

### 1.5.0

#### Baru

- Aplikasi baru: NVDA dapat membacakan pesan baru di kanal yang terbuka begitu pesan itu masuk. Nonaktif secara bawaan; NVDA+alt+a mengaktifkan atau menonaktifkannya.
- Aplikasi baru: NVDA+alt+i dan NVDA+alt+o membacakan lagi pesan-pesan terakhir tanpa meninggalkan kolom pesan.
- Aplikasi baru: NVDA mengucapkan siapa yang sedang mengetik, seperti di aplikasi lama; NVDA+alt+e mengucapkannya saat diminta.
- Aplikasi lama: NVDA+alt+n dan NVDA+alt+p memberi tahu bahwa keduanya untuk aplikasi baru.

#### Diperbaiki

- Aplikasi baru: setelah NVDA+alt+n, mode jelajah langsung berfungsi.
- Aplikasi baru: saat Anda berganti saluran, fokus pindah ke kolom pesan tanpa direbut dari Anda jika Anda sudah melakukan hal lain.
- Aplikasi baru: saat Discord macet, NVDA tidak lagi ikut menunggu dan memberi tahu bahwa Discord tidak merespons.
- Aplikasi baru: teks yang baru saja Anda kirim tidak lagi dibaca ulang.
- Aplikasi baru: K, B, dan F menempatkan kursor pada elemen itu sendiri, tidak lagi tepat sebelumnya.
- Aplikasi baru: NVDA+F7 mengurutkan judul menurut tingkat, dan bertindak pada elemen yang dipilih meskipun halaman sudah berubah.
- Aplikasi baru: Baca semua tidak lagi menggulir pesan saat membacanya.
- Aplikasi baru: proses kembali ke pesan terbaru berhenti begitu Anda melakukan hal lain.
- Aplikasi baru: jika ditekan dua kali, NVDA+alt+p hanya membaca rincian koneksi suara.
- Aplikasi baru: NVDA+alt+r selalu menulis laporan, bahkan saat halaman tidak dapat dibaca.
- Kedua aplikasi: pembaruan kini benar-benar dicari setiap 3 jam, dan sekali lagi setelah 5 menit jika tidak ada jaringan.
- Kedua aplikasi: saat pembaruan ditawarkan, fokus berada di Besok, sehingga Enter yang ditekan pada saat itu tidak memasangnya; pertanyaannya diucapkan lagi saat Anda kembali ke jendelanya.
- Kedua aplikasi: pembaruan yang sudah dipasang tidak lagi ditawarkan sebelum NVDA dimulai ulang.

### 1.4.2

#### Baru

- Aplikasi baru: pembacaan lebih cepat; pesan atau reaksi baru hanya menyegarkan bagian jendela tempat hal itu terjadi.
- Aplikasi baru: kolom pencarian (pencarian server, Ctrl+K, emoji) adalah kolom edit; tombol E menuju ke kolom tersebut.
- Aplikasi baru: NVDA+alt+p langsung mengucapkan ping; ditekan dua kali, juga rata-rata dan kehilangan paket.
- Aplikasi baru: tombol D menjangkau setiap wilayah Discord, dan saluran yang terbuka diumumkan sebagai halaman saat ini.
- Aplikasi baru: opsi menu yang membuka opsi lain diumumkan sebagai submenu.
- Aplikasi lama: saat Anda berganti saluran, fokus pindah ke kolom pesan, bukan ke daftar anggota.
- Aplikasi lama: saat Anda berganti saluran, mode jelajah tetap aktif di kolom pesan; tekan Enter untuk menulis.
- Aplikasi lama: NVDA+alt+n dan pengaturan mode jelajah tidak lagi berlaku untuknya; mode jelajah selalu dipertahankan.
- Kedua aplikasi: di tempat Anda tidak dapat menulis, kursor pindah ke pesan terakhir dan NVDA membacanya.
- Kedua aplikasi: dua tombol di pengaturan, untuk memeriksa pembaruan stabil atau prarilis.
- Kedua aplikasi: pembaruan dicari setiap kali NVDA dimulai dan setiap 3 jam; pertanyaannya dapat ditunda 1, 3, atau 7 hari, dan menutupnya akan menundanya selama satu hari.
- Kedua aplikasi: laporan tidak menyimpan apa pun dari teks, bahkan panjang kata sekalipun.
- Panduan ini memiliki catatan rilis.

#### Diperbaiki

- Aplikasi baru: saat Anda berganti saluran, fokus pindah ke kolom pesan dengan lebih andal.
- Aplikasi baru: Ctrl+End di daftar pesan selalu menuju pesan terakhir, dan jauh lebih cepat.
- Aplikasi baru: tidak ada lagi kata dalam pesan yang hilang atau terpotong.
- Aplikasi baru: pesan di kotak masuk dibaca beserta waktunya, dan nama tidak lagi dibaca dua kali.
- Aplikasi baru: saat elemen di bawah kursor menghilang, kursor tetap berada di dekat tempatnya.
- Aplikasi baru: tombol Applications membuka menu elemen yang tepat meskipun berada di luar layar, lalu kembali ke tempat yang sama.
- Aplikasi baru: aktivitas, tag server, dan kartu tautan dibaca seluruhnya.

### 1.4.0

#### Baru

- Kedua aplikasi: NVDA+alt+n beralih antara mode jelajah add-on dan akses keyboard bawaan Discord.
- Kedua aplikasi: kategori Discord App Access di pengaturan NVDA.
- Kedua aplikasi: panduan ini, dalam 30 bahasa Discord.
- Kedua aplikasi: laporan bersifat anonim.
- Aplikasi baru: saat Anda berganti server atau saluran, fokus pindah ke kolom pesan.
- Aplikasi baru: setelah menggulir ke atas, tombol setelah daftar pesan membawa kembali ke pesan terbaru; Ctrl+End melakukan hal yang sama.
- Aplikasi baru: koma dan Shift+koma melompat ke akhir atau awal daftar atau pesan.
- Aplikasi baru: Ctrl+6 membuka server ke-6 pada keyboard yang tombol ini menghasilkan "-".
- Aplikasi baru: Enter melipat atau membuka kategori saluran dan membuka tombol yang memiliki menu.
- Aplikasi baru: Escape menutup kotak masuk, pengaturan, dan dialog lain; di kolom pesan, kembali ke mode jelajah.
- Aplikasi baru: tombol yang hanya muncul di bawah mouse, seperti "Lompat", dapat dijangkau.
- Aplikasi baru: NVDA+alt+p mengucapkan ping di saluran suara.
- Aplikasi baru: jika Discord macet, NVDA memberitahukannya alih-alih ikut macet.

#### Diperbaiki

- Aplikasi baru: mengetik di kolom pesan tidak lagi tersendat.
- Aplikasi baru: pesan dengan beberapa baris dibaca seluruhnya, baris demi baris.
- Aplikasi baru: pesan yang menyusul pesan lain dari orang yang sama menyebutkan waktunya.
- Aplikasi baru: teks pesan yang diedit tidak lagi dibaca sebagai judul.
- Aplikasi baru: pesan lama dan daftar panjang (teman, anggota) dimuat sepenuhnya saat Anda membacanya.
- Aplikasi baru: pesan langsung belum dibaca di bagian atas daftar server ditampilkan satu per baris, dan masing-masing dapat dibuka.
- Aplikasi baru: Enter tidak lagi dapat mengirim draf secara tidak sengaja.
- Aplikasi baru: setelah mengirim pesan, kata terakhirnya tidak lagi menyambung dengan kata pertama pesan berikutnya.
- Aplikasi baru: durasi panggilan tidak lagi menyela ucapan.
- Aplikasi baru: di pengaturan, tombol radio yang dipilih diumumkan sebagai dicentang dan nilai hanya dibaca sekali.

### 1.3.1

#### Baru

- Kedua aplikasi: NVDA+alt+f mendaftar kesalahan ejaan di kolom pesan.
- Aplikasi baru: kata yang salah eja memainkan suara saat Anda mengetik, dan tombol Applications menawarkan koreksi.
- Aplikasi baru: pesan lama dimuat saat Anda mencapai bagian atas saluran.

#### Diperbaiki

- Aplikasi baru: di kolom pesan, tombol Applications membuka menu kata pada posisi kursor.
- Aplikasi baru: teks kolom pesan hanya dibaca sekali.

### 1.3.0

#### Baru

- Dukungan untuk aplikasi Discord baru (Phoenix): mode jelajah seperti pada halaman web, dengan tombol navigasi cepat, judul, dan wilayah, pada halaman yang mengikuti Discord dengan sendirinya.
- Aplikasi baru: Enter pada server atau pesan langsung akan membukanya.
- Aplikasi baru: mikrofon dan suara adalah sakelar; Ctrl+Shift+M dan Ctrl+Shift+D menyebutkan apa yang berubah.
- Aplikasi baru: tombol Applications membuka menu elemen yang sedang aktif.

### 1.2.1

#### Diperbaiki

- Pertanyaan pembaruan tidak lagi membuat NVDA macet, dan dibaca sebelum tombol-tombolnya.

### 1.2.0

#### Diperbaiki

- Add-on berfungsi bersama add-on Discord Message Hotkeys.

### 1.1.0

#### Baru

- Add-on memeriksa pembaruan sekali sehari; Anda dapat langsung memasang, atau minta ditanya lagi besok atau dalam 7 hari.

### 1.0.0

Versi publik pertama, untuk aplikasi lama.

#### Baru

- Menu konteks dibaca seluruhnya; pada penggeser volume pengguna, atas dan bawah berpindah di dalam menu.
- Daftar server beralih ke mode fokus dengan sendirinya.
- Tombol kamera, berbagi layar, dan aktivitas menyebutkan fungsinya.
- Add-on berbicara dalam 30 bahasa Discord dan memeriksa pembaruan di GitHub.
