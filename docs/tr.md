# Discord App Access

Discord'un iki masaüstü uygulamasını da NVDA ile kullanılabilir hale getirir: yeni uygulama (Phoenix) ve eski uygulama. Discord'un her dilinde çalışır. NVDA 2025.1 veya üstünü gerektirir.

## Discord'u kullanmanın iki yolu

Discord'da NVDA+alt+n tuşuna basarak istediğiniz zaman ikisi arasında geçiş yapabilirsiniz; NVDA hangisinin açık olduğunu söyler. Seçim NVDA yeniden başlatıldıktan sonra da korunur.

- Eklentinin yolu (varsayılan olarak açık): bir web sayfasındaki gibi göz atma kipi ve aşağıda anlatılan tüm iyileştirmeler.
- Discord'un kendi yolu: eklenti sayfa oluşturmaz. Discord'un kendi tuşlarıyla (Tab, oklar, F6) dolaşırsınız ve Discord'un tüm tuşları ona ulaşır, örneğin bir mesajda Q, R veya E.

Aynı seçim NVDA ayarlarında, Discord App Access kategorisinde de vardır: “Discord'da göz atma kipini kullan”.

## Tuşlar

Bu tuşlar yalnızca Discord'da çalışır. NVDA'nın Girdi hareketleri bölümünde, Discord kategorisinde değiştirilebilir.

- NVDA+F5: tüm pencereyi yeniden oku (yeni uygulama).
- NVDA+F7: başlıkların, bağlantıların, düğmelerin ve diğer öğelerin listesi (yeni uygulama).
- Escape: içinde olduğunuz iletişim kutusunu kapatır; mesaj alanında göz atma kipine döner.
- Ctrl+End: mesaj listesinde son mesaja gider.
- Applications veya Shift+F10: üzerinde bulunduğunuz öğenin menüsü; yanlış yazılmış bir kelimede düzeltmeler.
- NVDA+alt+f: mesaj alanındaki yazım hatalarını listele.
- NVDA+alt+p: bir ses kanalında ping değerini söyle; iki kez basılırsa ortalamayı ve paket kaybını da söyler.
- Ctrl+Shift+M ve Ctrl+Shift+D: Discord'un mikrofon ve ses tuşları; NVDA neyin değiştiğini söyler.
- Ctrl+6: bu tuşun "-" verdiği klavyelerde (Fransız AZERTY) 6. sunucuyu aç.
- NVDA+alt+m: son menü seçeneğine dön (eski uygulama).
- NVDA+alt+r: geçerli öğe hakkında anonim bir rapor kaydet.
- NVDA+alt+n: eklentinin yolu ile Discord'un kendi yolu arasında geçiş yap (göz atma kipi açık veya kapalı).

## Ayarlar

NVDA ayarlarında Discord App Access kategorisinin üç seçeneği vardır:

- Discord'da göz atma kipini kullan (varsayılan olarak açık). Kapalıyken eklenti sayfa oluşturmaz: Discord'un kendi klavye erişimini (Tab, oklar, F6) kullanırsınız ve Discord'un tüm tuşları ona ulaşır, örneğin bir mesajda Q, R veya E. NVDA+alt+n aynı şeyi yapar.
- Güncellemeleri günde bir kez GitHub'da denetle (eklenti Eklenti Mağazası'ndan geldiyse gösterilmez).
- Ön sürümleri de öner (varsayılan olarak kapalı; eklenti Eklenti Mağazası'ndan geldiyse gösterilmez). Ön sürümler, resmî sürümden önce GitHub'da yayımlanan test sürümleridir. Daha az test edilmiştir ve kararlı sürümlerden daha fazla hata içerebilir.

## Yeni uygulama

- Discord'un kendi klavye erişimi çalışır: F6 alanları arasında, Tab öğeler arasında gezinir. Eklenti, eski uygulamada olduğu gibi göz atma kipini bunun üzerine ekler.
- Discord'un pencerelerinde (sabitlenmiş mesajlar, gelen kutusu) NVDA imlecinin altındaki mesajın üzerine fare getirilir; böylece yalnızca fare üzerindeyken görünen düğmelere, örneğin “Git” düğmesine, ulaşılabilir. Discord ön planda olmalıdır.
- Göz atma kipi bir web sayfasındaki gibi çalışır: oklar, hızlı gezinme tuşları (mesajlar için H, bölgeler için D, düğmeler için B, bağlantılar için K, düzenleme alanları için E, liste öğeleri için I), etkinleştirmek için Enter.
- Sayfa Discord'u kendiliğinden izler: yeni mesajlar, kanal değişiklikleri.
- Kanal değiştirdiğinizde odak mesaj alanına gider; yazamadığınız yerde imleç son mesaja gider.
- Bir kanalın en üstüne ulaştığınızda eski mesajlar yüklenir; uzun listeler (arkadaşlar, üyeler) sonuna ulaştığınızda yüklenir.
- Bir sunucu veya doğrudan mesaj üzerinde Enter onu açar; bir kanal kategorisinde daraltır veya genişletir.
- Yanlış yazılmış kelimeler, siz yazarken NVDA'nın hata sesini çalar.
- Mikrofon ve ses birer anahtardır: onlara ulaşmak için X tuşuna basın.
- Virgül ve Shift+virgül, bir listenin veya iletinin sonuna ya da başına atlar.
- Discord donarsa NVDA onunla birlikte donmak yerine bunu söyler.

## Eski uygulama

- Bağlam menüleri tamamen okunur; kullanıcı ses düzeyi kaydırıcısında sol ve sağ ses düzeyini değiştirir, yukarı ve aşağı menüde gezdirir.
- Sunucu listesi kendiliğinden odak kipine geçer.
- Kanal değiştirdiğinizde odak üye listesine değil, mesaj alanına gider.

## Güncellemeler

Eklenti günde bir kez GitHub'da yeni sürüm olup olmadığına bakar ve yüklemeden önce sorar. “Ön sürümleri de öner” işaretliyse eklenti test sürümlerini de önerir ve bunu sorusunda belirtir. Ön sürümler daha az test edilmiştir ve kararlı sürümlerden daha fazla hata içerebilir. Eklenti Add-on Store'dan yüklendiyse denetim yapılmaz: güncellemeyi Store yapar.

## Sorun bildirme

Sorunun yaşandığı öğede NVDA+alt+r tuşlarına basın. Rapor `%APPDATA%\nvda\discordAppAccess-reports` klasörüne kaydedilir. Rapor anonimdir: kişi, sunucu ve kanal adları, mesajlar ve sayılar dosya kaydedilmeden önce nötr kodlarla (m1, m2, 0) değiştirilir. Bir açıklamayla birlikte [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) üzerinden gönderin.

Sorular, fikirler ve geri bildirimler [tartışmalarda](https://github.com/Naxedim/DiscordAppAccess/discussions) memnuniyetle karşılanır.

## Lisans

GNU General Public License version 2. Yazar: Naxedim.
