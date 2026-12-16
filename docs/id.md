# Discord App Access

Discord App Access adalah add-on NVDA yang memudahkan penggunaan kedua aplikasi desktop Discord dengan pembaca layar:

- **aplikasi baru**, ditulis dengan Rust (Discord menyebutnya Phoenix; dapat dipilih di Pengaturan > Phoenix);
- **aplikasi lama**, yang dibangun di atas Chromium.

Add-on ini bekerja di semua bahasa Discord: ia mengandalkan struktur aplikasi, bukan teksnya. Pesan-pesannya sendiri dan panduan ini tersedia dalam 30 bahasa Discord.

## Instalasi

1. Unduh berkas `.nvda-addon` dari [rilis terbaru](https://github.com/Naxedim/DiscordAppAccess/releases/latest), atau pasang add-on dari Add-on Store NVDA.
2. Buka berkas tersebut dan konfirmasikan: NVDA memasang add-on dan meminta untuk memulai ulang.
3. Jika Anda pernah memakai add-on sebelumnya yang bernama "Discord Phoenix Access" atau "discordAccess", hapus add-on itu: Discord App Access melakukan semua yang dilakukan keduanya.

Add-on ini memerlukan NVDA 2025.1 atau yang lebih baru.

## Aplikasi baru (Phoenix)

Aplikasi baru tidak memberi NVDA halaman web: tanpa add-on ini, tidak ada mode jelajah sama sekali. Add-on ini membangunnya, mengikuti Discord di peramban web, dengan judul, wilayah, daftar, dan peran yang sama.

### Membaca jendela

- Mode jelajah bekerja seperti di halaman web: tombol panah membaca jendela, tombol navigasi cepat berfungsi (H untuk setiap pesan, D untuk wilayah, B untuk tombol, K untuk tautan, E untuk kolom edit, F untuk kolom formulir, I untuk item daftar), NVDA+F7 mendaftar elemen, Enter mengaktifkan, Shift dengan tombol panah memilih teks.
- NVDA+F5 membaca ulang seluruh jendela.
- Halaman mengikuti Discord: saat Anda berpindah kanal dan saat pesan baru masuk, tanpa Anda perlu berbuat apa-apa.
- Setiap pesan adalah item daftar; header-nya (penulis dan waktu) adalah judul tingkat 3. Pesan yang mengikuti pesan lain dari orang yang sama diawali dengan waktunya.
- Kotak masuk, pengaturan, Soundboard, dan berbagi layar adalah dialog, dengan judul-judul halaman web.
- Enter pada server atau pesan langsung membukanya; Enter pada kategori kanal melipat atau membukanya.
- Escape menutup dialog tempat Anda berada, bahkan ketika Discord meninggalkan fokusnya di tempat lain. Di kolom pesan, Escape kembali ke mode jelajah.

### Pesan

- Saat Anda mencapai pesan-pesan pertama sebuah kanal, pesan yang lebih lama dimuat.
- Setelah Anda menggulir ke atas, tombol "Ke pesan terbaru" mengikuti pesan terakhir yang dimuat, dan Ctrl+End di daftar pesan melakukan hal yang sama: Discord kembali ke pesan terbaru dan kursor pindah ke pesan terakhir. Di tempat lain, Ctrl+End tetap menjadi tombol NVDA.
- Daftar teman, pesan langsung, dan anggota memuat sisa itemnya saat Anda mencapai ujungnya.

### Menulis dan mengeja

Aplikasi baru tidak memberi tahu NVDA kata mana yang salah eja. Add-on ini memakai pemeriksa ejaan Windows (yang dipakai Edge dan Word), dalam bahasa NVDA Anda, atau bahasa Windows jika bahasa NVDA tidak punya kamus.

- Di kolom pesan, NVDA memutar bunyi kesalahan ejaan saat Anda mengetik kata yang salah eja, dan membacakan kesalahan seperti di peramban.
- NVDA+alt+f mendaftar kesalahan ejaan di kolom.
- Tombol Applications pada kata yang salah eja membuka menu: koreksi, Abaikan, Tambahkan ke kamus, dan menu bawaan Discord.

### Menu dan sakelar

- Tombol Applications dan Shift+F10 membuka menu elemen tempat Anda berada (aplikasi baru membuka menu elemen yang berada di bawah mouse).
- Di menu, tombol panah tidak lagi tersangkut pada kotak centang; panah kiri di submenu kembali ke opsi yang membukanya.
- Mikrofon dan suara adalah sakelar (tombol X). Ctrl+Shift+M dan Ctrl+Shift+D, tombol bawaan Discord, menyebutkan apa yang berubah.
- Tombol kamera, berbagi layar, dan aktivitas menyebutkan fungsinya.

### Suara

- Di kanal suara, NVDA+alt+p menyebutkan latensi rata-rata, latensi terakhir, dan kehilangan paket. Add-on membuka jendela detail suara, membacanya, dan menutupnya.

### Server

- Ctrl+6 membuka item ke-6 daftar server pada keyboard yang tombol ini menghasilkan "-" (AZERTY Prancis): aplikasi baru tidak melakukannya sendiri.

## Aplikasi lama

- Menu konteks (tombol Applications pada seseorang, kanal, atau pesan) dibacakan lengkap, termasuk bagian yang dihilangkan Discord dari nama opsi; opsi yang membuka submenu menyebutkannya.
- Pada penggeser volume pengguna, panah kiri dan kanan mengubah volume, panah atas dan bawah berpindah ke opsi menu lainnya.
- Saat Discord melepas fokus ke halaman sementara menu masih terbuka, fokus kembali ke opsi terakhir. NVDA+alt+m melakukannya secara manual.
- Daftar server beralih ke mode fokus dengan sendirinya: satu server per baris.
- Tombol kamera, berbagi layar, dan aktivitas menyebutkan fungsinya.

## Tombol

Semua tombol ini hanya bekerja di Discord. Tombol-tombol ini dapat diubah di Isyarat masukan NVDA, kategori Discord.

| Tombol | Tindakan |
| --- | --- |
| NVDA+F5 | Aplikasi baru: membaca ulang seluruh jendela |
| NVDA+F7 | Aplikasi baru: daftar elemen (judul, tautan, tombol...) |
| Escape | Aplikasi baru: menutup dialog tempat Anda berada; di kolom pesan, kembali ke mode jelajah |
| Ctrl+End | Aplikasi baru, di daftar pesan setelah menggulir ke atas: kembali ke pesan terbaru |
| Applications, Shift+F10 | Aplikasi baru: menu elemen tempat Anda berada; pada kata yang salah eja, koreksinya |
| NVDA+alt+f | Mendaftar kesalahan ejaan di kolom pesan |
| NVDA+alt+p | Aplikasi baru, di kanal suara: menyebutkan ping koneksi |
| Ctrl+Shift+M, Ctrl+Shift+D | Aplikasi baru: tombol bawaan Discord untuk mikrofon dan suara; NVDA menyebutkan apa yang berubah |
| Ctrl+6 | Aplikasi baru, keyboard yang tombol ini menghasilkan "-": membuka item ke-6 daftar server |
| NVDA+alt+m | Aplikasi lama: kembali ke opsi menu terakhir |
| NVDA+alt+r | Menulis laporan tentang elemen saat ini, di kedua aplikasi |

## Pembaruan

Sekali sehari, add-on mencari versi yang lebih baru di GitHub dan bertanya sebelum memasangnya: Pasang sekarang, Besok (juga Escape) atau Ingatkan dalam 7 hari. Pemeriksaan ini nonaktif jika add-on dipasang dari Add-on Store NVDA, yang menangani pembaruan sendiri. Tombol untuk pemeriksaan manual dapat ditetapkan di Isyarat masukan NVDA, kategori Discord.

## Yang dilakukan add-on atas nama Anda

Aplikasi baru tidak memberi NVDA cara untuk melakukan beberapa hal. Hanya dalam kasus-kasus ini, add-on bertindak seperti pengguna, di dalam jendela Discord:

- **Roda mouse**: untuk memuat pesan yang lebih lama, untuk mengembalikan pesan terbaru, untuk memuat sisa sebuah daftar, dan untuk menampilkan item daftar sebelum menunya terbuka. Roda adalah pesan yang dikirim ke jendela Discord: penunjuk mouse tidak bergerak.
- **Klik kanan**: tombol Applications dan Shift+F10 membuka menu elemen tempat Anda berada dengan klik kanan di posisinya.
- **Tombol**: mengganti kata yang salah eja mengetikkan koreksinya, melalui pesan yang dikirim ke jendela Discord, bukan penekanan tombol sungguhan. Enter dikirim untuk membuka server, pesan langsung, tombol dengan menu, atau jendela; Escape dikirim setelah fokus dikembalikan ke dialog, agar Discord menutupnya.

Di mana pun aplikasi baru menyediakan cara bertindak melalui UI Automation, add-on memakainya dan tidak mengirim apa pun. Di aplikasi lama, add-on hanya meneruskan tombol Anda sendiri ke Discord.

## Privasi dan jaringan

Satu-satunya koneksi adalah pemeriksaan pembaruan harian ke rilis GitHub add-on ini (tidak ada jika dipasang dari Add-on Store). Tidak ada yang dikumpulkan atau dikirim ke mana pun.

## Melaporkan masalah

1. Pergi ke elemen tempat masalah terjadi dan tekan NVDA+alt+r: add-on menulis laporan dan mengucapkan "Laporan Discord disimpan".
2. Laporan berada di folder `%APPDATA%\nvda\discordAppAccess-reports`. Laporan dapat berisi nama orang, server, dan kanal: bacalah sebelum membagikannya.
3. Buka isu di [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) dengan laporan tersebut dan apa yang Anda lakukan.

## Add-on lain

Discord App Access bekerja berdampingan dengan add-on Discord Message Hotkeys: NVDA hanya memuat satu modul untuk Discord, sehingga add-on ini menaruh modulnya sendiri di depan dan membangun di atas yang lain, yang tombolnya tetap berfungsi. Tidak ada aplikasi lain maupun add-on lain yang terpengaruh.

## Lisensi

GNU General Public License versi 2. Pembuat: Naxedim.
