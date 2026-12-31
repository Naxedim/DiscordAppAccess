# Discord App Access

Discord'un iki masaüstü uygulamasını da NVDA ile kullanılabilir hale getirir: yeni uygulama (Phoenix) ve eski uygulama. Discord'un her dilinde çalışır. NVDA 2025.1 veya üstünü gerektirir.

## Discord'u kullanmanın iki yolu

Yeni uygulamada NVDA+alt+n tuşuna basarak istediğiniz zaman ikisi arasında geçiş yapabilirsiniz; NVDA hangisinin açık olduğunu söyler. Seçim NVDA yeniden başlatıldıktan sonra da korunur.

- Eklentinin yolu (varsayılan olarak açık): bir web sayfasındaki gibi tarama kipi ve aşağıda anlatılan tüm iyileştirmeler.
- Discord'un kendi yolu: eklenti sayfa oluşturmaz. Discord'un kendi tuşlarıyla (Tab, oklar, F6) dolaşırsınız ve Discord'un tüm tuşları ona ulaşır, örneğin bir mesajda Q, R veya E.

Aynı seçim NVDA ayarlarında, Discord App Access kategorisinde de vardır: “Yeni Discord uygulamasında tarama kipini kullan”. Eski uygulama zaten bir web sayfasıdır: tarama kipi orada her zaman açık kalır ve Discord'un kendi tuşlarını kullanmak için NVDA+boşluk yeterlidir.

## Tuşlar

Bu tuşlar yalnızca Discord'da çalışır. NVDA+alt ile başlayanlar değiştirilebilir: Discord'dayken NVDA menüsünü açın, Tercihler, Girdi Hareketleri, Discord kategorisi.

- NVDA+F5: tüm pencereyi yeniden oku (yeni uygulama).
- NVDA+F7: başlıkların, bağlantıların, düğmelerin ve diğer öğelerin listesi (yeni uygulama).
- Escape: içinde olduğunuz iletişim kutusunu kapatır; mesaj alanında tarama kipine döner.
- Ctrl+End: mesaj listesinde son mesaja gider.
- Applications veya Shift+F10: üzerinde bulunduğunuz öğenin menüsü; yanlış yazılmış bir kelimede düzeltmeler.
- NVDA+alt+f: mesaj alanındaki yazım hatalarını listele.
- NVDA+alt+p: bir ses kanalında ping değerini söyle; iki kez basılırsa ortalamayı ve paket kaybını da söyler (yeni uygulama).
- NVDA+alt+i: son mesajı, sonra öncekileri okur; NVDA+alt+o son mesaja doğru geri gider. Cümlenin ortasında bile olduğunuz yerde kalırsınız (yeni uygulama).
- NVDA+alt+a: yeni mesajları otomatik okumayı açar veya kapatır (yeni uygulama).
- NVDA+alt+e: kimin yazdığını söyler (yeni uygulama).
- NVDA+alt+v: bulunduğunuz kanala veya sunucuya çapa koyar ya da kaldırır; NVDA+alt+d: çapa listesi; NVDA+alt+q ve NVDA+alt+w: önceki ve sonraki çapa (yeni uygulama, deneysel, varsayılan olarak kapalı).
- Ctrl+Shift+M ve Ctrl+Shift+D: Discord'un mikrofon ve ses tuşları; NVDA neyin değiştiğini söyler.
- Ctrl+6: bu tuşun "-" verdiği klavyelerde (Fransız AZERTY) 6. sunucuyu aç.
- NVDA+alt+m: son menü seçeneğine dön (eski uygulama).
- NVDA+alt+r: geçerli öğe hakkında anonim bir rapor kaydet.
- NVDA+alt+n: eklentinin yolu ile Discord'un kendi yolu arasında geçiş yap, tarama kipi açık veya kapalı (yeni uygulama).

## Ayarlar

NVDA ayarlarında Discord App Access kategorisinin on iki seçeneği ve iki düğmesi vardır:

- Yeni Discord uygulamasında tarama kipini kullan (varsayılan olarak açık). Kapalıyken eklenti sayfa oluşturmaz: Discord'un kendi klavye erişimini (Tab, oklar, F6) kullanırsınız ve Discord'un tüm tuşları ona ulaşır, örneğin bir mesajda Q, R veya E. NVDA+alt+n aynı şeyi yapar. Eski uygulama değişmez.
- Bir kanal açıldığında odak (varsayılan olarak “Mesaj alanında”): her iki uygulamada. Yazamadığınız bir kanalda ilk seçenek son mesajı okur.
- Açık kanaldaki yeni mesajları otomatik oku (varsayılan olarak kapalı): siz mesaj alanında kalırken NVDA gelen her mesajın yazarını ve metnini söyler. Çok hareketli bir kanalda sık sık konuşur. NVDA+alt+a da aynı işi yapar.
- Yeni mesajları şöyle bildir (varsayılan olarak “Yazar ve metin”): yazar ve metin, yalnızca yazar veya yalnızca kısa bir ses.
- Bir kerede okunan en fazla yeni mesaj sayısı (varsayılan olarak 5, 1 ile 20 arasında): aynı anda daha fazlası geldiğinde NVDA kaç tane olduğunu söyler, sonra yalnızca sonuncuları okur.
- Yeni mesajların uzunluğu (varsayılan olarak “Mesajın tamamı”): NVDA uzun mesajları 100, 200, 500 veya 1000 karakterden sonra durdurur ve mesajın kesildiğini söyler. NVDA+alt+i her zaman mesajın tamamını okur.
- Mesaj saati (varsayılan olarak “Mesajlar yeniden okunurken”): hiçbir zaman söylenmez, NVDA+alt+i ve NVDA+alt+o ile söylenir veya mesaj geldiğinde de olmak üzere her zaman söylenir.
- Açık konuşmada kimin yazdığını bildir (varsayılan olarak açık), eski uygulamadaki gibi.
- Yazım denetleyicisi dili (varsayılan olarak “Otomatik”, yani NVDA'nın dili): Windows'un sözlüğü bulunan dillerden biri.
- Kanallarda ve sunucularda çapa kullan (deneysel, varsayılan olarak kapalı): yalnızca yeni uygulama. Çapa, bir kanalı veya sunucuyu hızlıca yeniden bulmanız için işaretler. Listede (NVDA+alt+d) Enter, başka bir sunucuda olsa bile çapayı açar, Delete ise kaldırır. Liste bir ağaçtır: her sunucu ve altında kanalları. NVDA+alt+q ve NVDA+alt+w yalnızca odağı, açık sunucunun çapaları arasında taşır. Ses kanalına hiçbir zaman kendiliğinden katılınmaz: odak kanala gider, Enter tuşuna siz basarsınız. Çapalar yalnızca bilgisayarınızda kaydedilir.
- GitHub'da güncellemeleri otomatik denetle (eklenti Eklenti Mağazası'ndan geldiyse gösterilmez).
- Ön sürümleri de sun (varsayılan olarak kapalı; eklenti Eklenti Mağazası'ndan geldiyse gösterilmez). Ön sürümler, resmî sürümden önce GitHub'da yayımlanan test sürümleridir. Daha az test edilmiştir ve kararlı sürümlerden daha fazla hata içerebilir.
- Kararlı sürümü denetle ve Ön sürümü denetle: GitHub'da hemen arama yapan iki düğme (eklenti Eklenti Mağazası'ndan geldiyse gösterilmez).

## Yeni uygulama

- Discord'un kendi klavye erişimi çalışır: F6 alanları arasında, Tab öğeler arasında gezinir. Eklenti, eski uygulamada olduğu gibi tarama kipini bunun üzerine ekler.
- Discord'un pencerelerinde (sabitlenmiş mesajlar, gelen kutusu) NVDA imlecinin altındaki mesajın üzerine fare getirilir; böylece yalnızca fare üzerindeyken görünen düğmelere, örneğin “Git” düğmesine, ulaşılabilir. Discord ön planda olmalıdır.
- Tarama kipi bir web sayfasındaki gibi çalışır: oklar, hızlı gezinme tuşları (mesajlar için H, bölgeler için D, düğmeler için B, bağlantılar için K, düzenleme alanları için E, liste öğeleri için I), etkinleştirmek için Enter.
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
- Kanal değiştirdiğinizde odak üye listesine değil, mesaj alanına gider ve tarama kipi açık kalır: yazmak için Enter tuşuna basın.

## Güncellemeler

NVDA her başladığında ve ardından 3 saatte bir, eklenti GitHub'da yeni sürüm olup olmadığına bakar ve yüklemeden önce sorar: şimdi, yarın, 3 gün sonra veya 7 gün sonra. Soru kapatılırsa bir gün ertelenir. “Ön sürümleri de sun” işaretliyse eklenti test sürümlerini de önerir ve bunu sorusunda belirtir. Ön sürümler daha az test edilmiştir ve kararlı sürümlerden daha fazla hata içerebilir. Eklenti Add-on Store'dan yüklendiyse denetim yapılmaz: güncellemeyi Store yapar.

## Sorun bildirme

Sorunun yaşandığı öğede NVDA+alt+r tuşlarına basın. Rapor `%APPDATA%\nvda\discordAppAccess-reports` klasörüne kaydedilir. Rapor anonimdir: kişi, sunucu ve kanal adları, mesajlar ve sayılar dosya kaydedilmeden önce nötr kodlarla (m1, m2, 0) değiştirilir. Bir açıklamayla birlikte [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) üzerinden gönderin.

Sorular, fikirler ve geri bildirimler [tartışmalarda](https://github.com/Naxedim/DiscordAppAccess/discussions) memnuniyetle karşılanır.

## Lisans

GNU General Public License version 2. Yazar: Naxedim.

## Sürüm notları

En yeni sürüm en üsttedir.

### 1.5.1

#### Yenilikler

- Yeni uygulama: yeni mesajların nasıl bildirileceğini (yazar ve metin, yalnızca yazar veya bir ses), bir kerede kaç tanesinin okunacağını ve ne kadar uzun olabileceklerini siz seçersiniz.
- Yeni uygulama: mesaj saatinin ne zaman söyleneceğini siz seçersiniz.
- Yeni uygulama: yazım denetleyicisinin dilini siz seçersiniz.
- Her iki uygulama: bir kanal açıldığında odağın nereye gideceğini seçersiniz (mesaj alanı, son mesaj veya Discord'un koyduğu yer).
- Yeni uygulama, deneysel: kanalları ve sunucuları hızlıca yeniden bulmak için çapalar. Ayarlardan açın.

#### Düzeltmeler

- Yeni uygulama: düzeltmeyi seçtikten sonra yanlış yazılmış kelime daha hızlı değiştirilir.

### 1.5.0

#### Yenilikler

- Yeni uygulama: NVDA, açık kanaldaki yeni mesajları geldikleri anda okuyabilir. Varsayılan olarak kapalıdır; NVDA+alt+a bunu açar veya kapatır.
- Yeni uygulama: NVDA+alt+i ve NVDA+alt+o, mesaj alanından çıkmadan son mesajları yeniden okur.
- Yeni uygulama: NVDA, eski uygulamadaki gibi kimin yazdığını söyler; NVDA+alt+e bunu istendiğinde söyler.
- Eski uygulama: NVDA+alt+n ve NVDA+alt+p, yeni uygulama için olduklarını söyler.

#### Düzeltmeler

- Yeni uygulama: NVDA+alt+n tuşlarından sonra tarama kipi hemen çalışır.
- Yeni uygulama: kanal değiştirdiğinizde odak mesaj alanına gider, ancak başka bir şeyle uğraşmaya başladıysanız odak sizden alınmaz.
- Yeni uygulama: Discord donduğunda NVDA artık onunla birlikte beklemez ve Discord'un yanıt vermediğini söyler.
- Yeni uygulama: az önce gönderdiğiniz metin artık yeniden okunmaz.
- Yeni uygulama: K, B ve F imleci artık öğenin hemen öncesine değil, öğenin kendisine koyar.
- Yeni uygulama: NVDA+F7 başlıkları düzeylerine göre sıralar ve sayfa değişmiş olsa bile seçilen öğe üzerinde işlem yapar.
- Yeni uygulama: Tümünü oku artık mesajları okurken kaydırmaz.
- Yeni uygulama: son mesajlara dönüş, başka bir şey yaptığınız anda durur.
- Yeni uygulama: iki kez basıldığında NVDA+alt+p yalnızca ses bağlantısının ayrıntılarını okur.
- Yeni uygulama: sayfa okunamadığında bile NVDA+alt+r her zaman bir rapor yazar.
- Her iki uygulama: güncellemeler artık gerçekten 3 saatte bir, ağ yoksa 5 dakika sonra yeniden denetlenir.
- Her iki uygulama: bir güncelleme önerildiğinde odak Yarın düğmesindedir, böylece o anda basılan Enter onu yüklemez; penceresine döndüğünüzde soru yeniden söylenir.
- Her iki uygulama: yüklenmiş bir güncelleme, NVDA yeniden başlatılmadan önce artık tekrar önerilmez.

### 1.4.2

#### Yenilikler

- Yeni uygulama: daha hızlı okuma; yeni bir mesaj veya tepki, pencerenin yalnızca gerçekleştiği bölümünü yeniler.
- Yeni uygulama: arama alanları (sunucu araması, Ctrl+K, emoji) düzenleme alanıdır; E tuşu bunlara gider.
- Yeni uygulama: NVDA+alt+p ping değerini hemen söyler; iki kez basılırsa ortalamayı ve paket kaybını da söyler.
- Yeni uygulama: D tuşu Discord'un her bölgesine ulaşır ve açık kanal geçerli sayfa olarak duyurulur.
- Yeni uygulama: başka seçenekler açan bir menü seçeneği alt menü olarak duyurulur.
- Eski uygulama: kanal değiştirdiğinizde odak üye listesi yerine mesaj alanına gider.
- Eski uygulama: kanal değiştirdiğinizde mesaj alanında tarama kipi açık kalır; yazmak için Enter tuşuna basın.
- Eski uygulama: NVDA+alt+n ve tarama kipi ayarı artık onu etkilemiyor; tarama kipi her zaman açık kalır.
- Her iki uygulama: yazamadığınız yerde imleç son mesaja gider ve NVDA onu okur.
- Her iki uygulama: ayarlarda, kararlı bir güncellemeyi veya bir ön sürümü denetlemek için iki düğme.
- Her iki uygulama: güncellemeler NVDA her başladığında ve 3 saatte bir denetlenir; soru 1, 3 veya 7 gün ertelenebilir, kapatılırsa bir gün ertelenir.
- Her iki uygulama: raporlar metinlerden hiçbir şey saklamaz, kelimelerin uzunluğunu bile.
- Bu kılavuzda sürüm notları var.

#### Düzeltmeler

- Yeni uygulama: kanal değiştirdiğinizde odak mesaj alanına daha güvenilir biçimde gider.
- Yeni uygulama: mesaj listesinde Ctrl+End her zaman son mesaja gider, üstelik çok daha hızlı.
- Yeni uygulama: bir mesajın hiçbir kelimesi artık kaybolmuyor veya kesilmiyor.
- Yeni uygulama: gelen kutusundaki mesajlar saatleriyle birlikte okunur ve ad artık iki kez okunmaz.
- Yeni uygulama: imlecin altındaki öğe kaybolduğunda imleç yerinin yakınında kalır.
- Yeni uygulama: Applications tuşu, öğe ekran dışında olsa bile doğru öğenin menüsünü açar, ardından aynı yere döner.
- Yeni uygulama: etkinlikler, sunucu etiketleri ve bağlantı kartları tamamen okunur.

### 1.4.0

#### Yenilikler

- Her iki uygulama: NVDA+alt+n, eklentinin tarama kipi ile Discord'un kendi klavye erişimi arasında geçiş yapar.
- Her iki uygulama: NVDA ayarlarında Discord App Access kategorisi.
- Her iki uygulama: Discord'un 30 dilinde bu kılavuz.
- Her iki uygulama: raporlar anonimdir.
- Yeni uygulama: sunucu veya kanal değiştirdiğinizde odak mesaj alanına gider.
- Yeni uygulama: yukarı kaydırdıktan sonra mesaj listesinin ardındaki bir düğme son mesajlara döndürür; Ctrl+End de aynısını yapar.
- Yeni uygulama: virgül ve Shift+virgül, bir listenin veya iletinin sonuna ya da başına atlar.
- Yeni uygulama: bu tuşun "-" verdiği klavyelerde Ctrl+6, 6. sunucuyu açar.
- Yeni uygulama: Enter bir kanal kategorisini daraltır veya genişletir ve menüsü olan düğmeleri açar.
- Yeni uygulama: Escape gelen kutusunu, ayarları ve diğer iletişim kutularını kapatır; mesaj alanında tarama kipine döner.
- Yeni uygulama: yalnızca fare üzerindeyken görünen düğmelere, örneğin “Git” düğmesine, ulaşılabilir.
- Yeni uygulama: NVDA+alt+p bir ses kanalında ping değerini söyler.
- Yeni uygulama: Discord donarsa NVDA onunla birlikte donmak yerine bunu söyler.

#### Düzeltmeler

- Yeni uygulama: mesaj alanında yazarken artık gecikme olmuyor.
- Yeni uygulama: birden çok satırlı mesajlar satır satır, tamamen okunur.
- Yeni uygulama: aynı kişinin bir mesajını izleyen mesaj kendi saatini söyler.
- Yeni uygulama: düzenlenen bir mesajın metni artık başlık olarak okunmuyor.
- Yeni uygulama: eski mesajlar ve uzun listeler (arkadaşlar, üyeler) siz okudukça eksiksiz yüklenir.
- Yeni uygulama: sunucu listesinin en üstündeki okunmamış doğrudan mesajlar her satırda bir tanedir ve her biri açılabilir.
- Yeni uygulama: Enter artık yanlışlıkla bir taslak gönderemez.
- Yeni uygulama: bir mesaj gönderdikten sonra son kelimesi artık sonraki mesajın ilk kelimesine yapışmıyor.
- Yeni uygulama: arama süresi artık konuşmayı kesmiyor.
- Yeni uygulama: ayarlarda, seçili radyo düğmesi işaretli olarak duyurulur ve değerler bir kez okunur.

### 1.3.1

#### Yenilikler

- Her iki uygulama: NVDA+alt+f mesaj alanındaki yazım hatalarını listeler.
- Yeni uygulama: yanlış yazılmış kelimeler siz yazarken bir ses çalar ve Applications tuşu düzeltmeler sunar.
- Yeni uygulama: bir kanalın en üstüne ulaştığınızda eski mesajlar yüklenir.

#### Düzeltmeler

- Yeni uygulama: mesaj alanında Applications tuşu, imlecin bulunduğu kelimenin menüsünü açar.
- Yeni uygulama: mesaj alanının metni yalnızca bir kez okunur.

### 1.3.0

#### Yenilikler

- Yeni Discord uygulaması (Phoenix) desteği: Discord'u kendiliğinden izleyen bir sayfada, hızlı gezinme tuşları, başlıklar ve bölgelerle, bir web sayfasındaki gibi tarama kipi.
- Yeni uygulama: bir sunucu veya doğrudan mesaj üzerinde Enter onu açar.
- Yeni uygulama: mikrofon ve ses birer anahtardır; Ctrl+Shift+M ve Ctrl+Shift+D neyin değiştiğini söyler.
- Yeni uygulama: Applications tuşu, üzerinde bulunduğunuz öğenin menüsünü açar.

### 1.2.1

#### Düzeltmeler

- Güncelleme sorusu artık NVDA'yı dondurmuyor ve düğmelerinden önce okunuyor.

### 1.2.0

#### Düzeltmeler

- Eklenti, Discord Message Hotkeys eklentisiyle birlikte çalışır.

### 1.1.0

#### Yenilikler

- Eklenti günde bir kez güncellemeleri denetler; hemen yükleyebilir veya yarın ya da 7 gün sonra yeniden sorulmasını seçebilirsiniz.

### 1.0.0

Eski uygulama için ilk genel sürüm.

#### Yenilikler

- Bağlam menüleri tamamen okunur; kullanıcı ses düzeyi kaydırıcısında yukarı ve aşağı menüde gezdirir.
- Sunucu listesi kendiliğinden odak kipine geçer.
- Kamera, ekran paylaşımı ve etkinlik düğmeleri ne yaptıklarını söyler.
- Eklenti Discord'un 30 dilini konuşur ve güncellemeleri GitHub'da denetler.
