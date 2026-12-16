# Discord App Access

Discord App Access, Discord'un iki masaüstü uygulamasını da ekran okuyucuyla kullanmayı kolaylaştıran bir NVDA eklentisidir:

- Rust ile yazılmış **yeni uygulama** (Discord buna Phoenix diyor; Ayarlar > Phoenix bölümünden seçilebilir);
- Chromium üzerine kurulu **eski uygulama**.

Discord'un tüm dillerinde çalışır: uygulamaların metinlerine değil, yapısına dayanır. Eklentinin kendi iletileri ve bu kılavuz, Discord'un 30 dilinde mevcuttur.

## Kurulum

1. [Son sürümden](https://github.com/Naxedim/DiscordAppAccess/releases/latest) `.nvda-addon` dosyasını indirin veya eklentiyi NVDA Add-on Store üzerinden kurun.
2. Dosyayı açın ve onaylayın: NVDA eklentiyi kurar ve yeniden başlatma ister.
3. "Discord Phoenix Access" veya "discordAccess" adlı önceki eklentiyi kullandıysanız, kaldırın: Discord App Access onların yaptığı her şeyi yapar.

Eklenti NVDA 2025.1 veya daha yenisini gerektirir.

## Yeni uygulama (Phoenix)

Yeni uygulama NVDA'ya bir web sayfası sunmaz: bu eklenti olmadan hiç tarama kipi yoktur. Eklenti, bir web tarayıcısındaki Discord'u örnek alarak, aynı başlıklar, bölgeler, listeler ve rollerle bir tarama kipi oluşturur.

### Pencereyi okumak

- Tarama kipi bir web sayfasındaki gibi çalışır: ok tuşları pencereyi okur, hızlı gezinti tuşları çalışır (her ileti için H, bölgeler için D, düğmeler için B, bağlantılar için K, düzenleme alanları için E, form alanları için F, liste öğeleri için I), NVDA+F7 öğeleri listeler, Enter etkinleştirir, Shift ile ok tuşları metni seçer.
- NVDA+F5 tüm pencereyi yeniden okur.
- Sayfa Discord'u izler: kanal değiştirdiğinizde ve yeni iletiler geldiğinde, siz bir şey yapmadan.
- Her ileti bir liste öğesidir; başlığı (yazar ve saat) 3. düzey bir başlıktır. Aynı kişinin bir önceki iletisini izleyen bir ileti saatiyle başlar.
- Gelen kutusu, ayarlar, Soundboard ve ekran paylaşımı, web sayfasının başlıklarıyla birlikte birer iletişim kutusudur.
- Bir sunucuda veya özel iletide Enter onu açar; bir kanal kategorisinde Enter onu daraltır veya genişletir.
- Escape, Discord odağı başka yerde bıraksa bile içinde bulunduğunuz iletişim kutusunu kapatır. İleti alanında Escape tarama kipine geri döner.

### İletiler

- Bir kanalın ilk iletilerine ulaştığınızda daha eski iletiler yüklenir.
- Yukarı kaydırdıktan sonra, yüklenen son iletinin ardından bir "Son mesajlara git" düğmesi gelir; ileti listesinde Ctrl+End da aynı işi yapar: Discord en son iletilere geri iner ve imleç sonuncuya gider. Başka yerlerde Ctrl+End, NVDA'nın tuşu olarak kalır.
- Arkadaş, özel ileti ve üye listeleri, sonlarına ulaştığınızda kalan öğeleri yükler.

### Yazma ve yazım denetimi

Yeni uygulama NVDA'ya hangi sözcüklerin yanlış yazıldığını bildirmez. Eklenti, NVDA dilinizde (NVDA'nın dilinin sözlüğü yoksa Windows dilinizde) Windows yazım denetleyicisini (Edge ve Word'ün kullandığı) kullanır.

- İleti alanında, yanlış yazılmış bir sözcük yazdığınızda NVDA yazım hatası sesini çalar ve hataları bir tarayıcıdaki gibi okur.
- NVDA+alt+f alandaki yazım hatalarını listeler.
- Yanlış yazılmış bir sözcükte Uygulamalar tuşu bir menü açar: düzeltmeler, Yoksay, Sözlüğe ekle ve Discord'un kendi menüsü.

### Menüler ve anahtarlar

- Uygulamalar tuşu ve Shift+F10, üzerinde bulunduğunuz öğenin menüsünü açar (yeni uygulama fare altındaki öğenin menüsünü açar).
- Menülerde ok tuşları artık onay kutularında takılmaz; bir alt menüde sol ok, onu açan seçeneğe geri döner.
- Mikrofon ve ses birer anahtardır (X tuşu). Discord'un kendi tuşları olan Ctrl+Shift+M ve Ctrl+Shift+D neyin değiştiğini söyler.
- Kamera, ekran paylaşımı ve etkinlik düğmeleri ne yaptıklarını söyler.

### Ses

- Bir ses kanalında NVDA+alt+p ortalama gecikmeyi, son gecikmeyi ve paket kaybını söyler. Eklenti ses ayrıntıları penceresini açar, okur ve kapatır.

### Sunucular

- Ctrl+6, bu tuşun "-" verdiği klavyelerde (Fransız AZERTY) sunucu listesinin 6. öğesini açar: yeni uygulama bunu kendisi yapmaz.

## Eski uygulama

- Bağlam menüleri (bir kişide, kanalda veya iletide Uygulamalar tuşu), Discord'un seçenek adında bıraktığı kısımlar da dahil, tam olarak okunur; bir alt menü açan seçenek bunu belirtir.
- Kullanıcı ses düzeyi çubuğunda sol ve sağ ok tuşları ses düzeyini değiştirir, yukarı ve aşağı ok tuşları menünün diğer seçeneklerine geçer.
- Bir menü hâlâ açıkken Discord odağı sayfaya bıraktığında, odak son seçeneğe geri döner. NVDA+alt+m bunu elle yapar.
- Sunucu listesi kendiliğinden odak kipine geçer: satır başına bir sunucu.
- Kamera, ekran paylaşımı ve etkinlik düğmeleri ne yaptıklarını söyler.

## Tuşlar

Bu tuşların tümü yalnızca Discord'da çalışır. NVDA'nın Girdi hareketleri iletişim kutusunda, Discord kategorisinde değiştirilebilir.

| Tuş | Eylem |
| --- | --- |
| NVDA+F5 | Yeni uygulama: tüm pencereyi yeniden oku |
| NVDA+F7 | Yeni uygulama: öğe listesi (başlıklar, bağlantılar, düğmeler...) |
| Escape | Yeni uygulama: içinde bulunduğunuz iletişim kutusunu kapat; ileti alanında tarama kipine dön |
| Ctrl+End | Yeni uygulama, yukarı kaydırdıktan sonra ileti listesinde: en son iletilere dön |
| Uygulamalar, Shift+F10 | Yeni uygulama: üzerinde bulunduğunuz öğenin menüsü; yanlış yazılmış bir sözcükte düzeltmeler |
| NVDA+alt+f | İleti alanının yazım hatalarını listele |
| NVDA+alt+p | Yeni uygulama, bir ses kanalında: bağlantının pingini söyle |
| Ctrl+Shift+M, Ctrl+Shift+D | Yeni uygulama: mikrofon ve ses için Discord'un kendi tuşları; NVDA neyin değiştiğini söyler |
| Ctrl+6 | Yeni uygulama, bu tuşun "-" verdiği klavyeler: sunucu listesinin 6. öğesini aç |
| NVDA+alt+m | Eski uygulama: son menü seçeneğine geri dön |
| NVDA+alt+r | Geçerli öğe hakkında, her iki uygulamada da bir rapor yaz |

## Güncellemeler

Eklenti günde bir kez GitHub'da daha yeni bir sürüm arar ve kurmadan önce sorar: Şimdi yükle, Yarın (Escape de) veya 7 gün sonra hatırlat. Eklenti, güncellemeleri kendisi yöneten NVDA Add-on Store üzerinden kurulduysa bu denetim kapalıdır. Elle denetim için bir tuş, NVDA'nın Girdi hareketleri iletişim kutusunda, Discord kategorisinde atanabilir.

## Eklentinin sizin adınıza yaptıkları

Yeni uygulama NVDA'ya bazı şeyleri yapma imkânı vermez. Yalnızca bu durumlarda eklenti, Discord'un penceresi içinde bir kullanıcı gibi davranır:

- **Fare tekerleği**: daha eski iletileri yüklemek, yeni olanları geri getirmek, bir listenin geri kalanını yüklemek ve menüsü açılmadan önce bir liste öğesini görünür hale getirmek için. Tekerlek, Discord'un penceresine gönderilen bir iletidir: fare imleci hareket etmez.
- **Sağ tıklama**: Uygulamalar tuşu ve Shift+F10, üzerinde bulunduğunuz öğenin menüsünü, öğenin bulunduğu yere sağ tıklayarak açar.
- **Tuşlar**: yanlış yazılmış bir sözcüğü değiştirmek, gerçek tuş basışlarıyla değil, Discord'un penceresine gönderilen iletilerle düzeltmeyi yazar. Bir sunucuyu, özel iletiyi, menülü bir düğmeyi veya bir pencereyi açmak için Enter gönderilir; Discord'un kapatması için, odak bir iletişim kutusuna geri konduktan sonra Escape gönderilir.

Yeni uygulamanın UI Automation ile işlem yapma yolu sunduğu her yerde eklenti onu kullanır ve hiçbir şey göndermez. Eski uygulamada eklenti yalnızca sizin kendi tuşlarınızı Discord'a iletir.

## Gizlilik ve ağ

Tek bağlantı, bu eklentinin GitHub sürümlerine yapılan günlük güncelleme denetimidir (Add-on Store üzerinden kurulduysa hiç yoktur). Hiçbir şey toplanmaz veya herhangi bir yere gönderilmez.

## Sorun bildirme

1. Sorunun yaşandığı öğeye gidin ve NVDA+alt+r tuşlarına basın: eklenti bir rapor yazar ve "Discord raporu kaydedildi" der.
2. Raporlar `%APPDATA%\nvda\discordAppAccess-reports` klasöründedir. Kişi, sunucu ve kanal adları içerebilirler: paylaşmadan önce okuyun.
3. Raporla ve yaptıklarınızla birlikte [GitHub](https://github.com/Naxedim/DiscordAppAccess/issues) üzerinde bir konu açın.

## Diğer eklentiler

Discord App Access, Discord Message Hotkeys eklentisiyle birlikte çalışır: NVDA Discord için yalnızca bir modül yükler, bu nedenle bu eklenti kendi modülünü öne koyar ve tuşları çalışmaya devam eden diğerinin üzerine kurulur. Başka hiçbir uygulama ve başka hiçbir eklenti etkilenmez.

## Lisans

GNU General Public License sürüm 2. Yazar: Naxedim.
