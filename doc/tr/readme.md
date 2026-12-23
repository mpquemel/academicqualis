# Academic Qualis — Kullanım Kılavuzu

**Sürüm 1.0.0** · Yazar: **Melhym Quemel** — <mpquemel@gmail.com> · [Proje sayfası](https://github.com/mpquemel/academicqualis)

## 1. Açıklama

**Academic Qualis** (`academicqualis`), panoya kopyalanan **ISSN** numarasından bir bilimsel derginin **Qualis CAPES** düzeyini tek bir kısayol tuşuyla sorgulayan bir NVDA eklentisidir.

Tek bir kısayolla şunları yapabilirsiniz:

- Derginin en güncel düzeyini ve değerlendirme dönemini dinleyebilirsiniz (örneğin, `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia`).
- Veri tabanında bulunan tüm değerlendirme dönemlerini ve derginin tüm değerlendirme alanlarını içeren bir geçmiş raporu açabilirsiniz.
- Tamamen **çevrimdışı** çalışabilirsiniz: veri tabanı eklentinin içine gömülüdür; hiçbir ağ erişimi yapılmaz ve hiçbir yere veri gönderilmez.

Eklenti; makale okurken, akademik çalışma yazarken veya aday dergileri karşılaştırırken Qualis düzeyini bilmesi gereken araştırmacılar, öğrenciler, editörler ve hakemler için tasarlanmıştır.

## 2. Gereksinimler

- **NVDA 2026.1 veya üzeri** (Python 3.13, 64-bit).
- **Windows 10 veya üzeri**.
- **İnternet bağlantısı gerekmez** — veri tabanı yereldir ve salt okunurdur.

## 3. Kurulum

1. `academicqualis-1.0.0.nvda-addon` paketini indirin.
2. Dosyayı doğrudan açın veya **NVDA menüsü → Araçlar → Eklenti Mağazası → Harici kaynaktan yükle** yolunu izleyip indirilen dosyayı seçin.
3. Kurulum istemini onaylayın ve istendiğinde NVDA'yı yeniden başlatın.
4. Bir ISSN sorgulamak için **NVDA+Shift+Q** tuşlarına basın.

Daha sonra kaldırmak için: **NVDA menüsü → Araçlar → Eklenti Mağazası → Yüklü eklentiler → Academic Qualis → Kaldır**.

## 4. Komutlar ve Klavye Kısayolları

| Kısayol | Kategori | İşlem |
|---|---|---|
| **NVDA+Shift+Q** | Academic Qualis | Panodaki ISSN'yi sorgular. **Tek basış:** en güncel düzeyi ve dönemi seslendirir. **Çift basış:** Qualis Capes geçmiş raporunu açar. **Üçüncü veya daha fazla basış:** yok sayılır (ek pencere açılmaz). |

Bu hareketi istediğiniz zaman **NVDA menüsü → Tercihler → Girdi Hareketleri → Academic Qualis** konumundan özelleştirebilirsiniz.

> **İpucu.** Betik "istek üzerine konuş" olarak işaretlenmiştir: NVDA'nın *istek üzerine* konuşma modunda (talep üzerine seslendirme) bile **NVDA+Shift+Q** tuşlarına basıldığında sonuç seslendirilir; çünkü bu komut kullanıcının açık bir isteğidir.

## 5. ISSN nasıl okunur

1. ISSN içeren bir metni kopyalayın — yalnızca ISSN'yi seçmeniz gerekmez. Örneğin, `Revista X dergisinde yayımlandı, ISSN 0004-2749, cilt 13` cümlesinin tamamını seçip **Ctrl+C** tuşlarına basabilirsiniz.
2. **NVDA+Shift+Q** tuşlarına basın.
3. Eklenti, metindeki ilk **geçerli** ISSN'yi çıkarır: `1234-5678` (tireli) ve `12345678` (tiresiz) biçimlerini kabul eder; kontrol basamağı `X` için büyük/küçük harf duyarlı değildir.
4. ISSN, **kontrol basamağı** (ISO 3297) ile doğrulanır. Gerçek bir ISSN olmayan sayılar — bir posta kodu, `20260708` gibi bir tarih, bir telefon numarası — yok sayılır ve arama metin boyunca devam eder.
5. Dergi, ancak doğrulamadan sonra yerleşik veri tabanında aranır.

> **Not.** Kopyalanan metinde birden fazla ISSN varsa ilk geçerli olan kullanılır. Farklı bir ISSN için yalnızca o ISSN'yi kopyalayın veya seçimi düzenleyin.

## 6. Adım adım kullanım

### 6.1 Tek basış — hızlı düzey

1. Bir ISSN kopyalayın, örneğin `0004-2749`.
2. **NVDA+Shift+Q** tuşlarına bir kez basın.
3. NVDA şu ifadeyi seslendirir: `Qualis A4 (2021-2024), Arquivos Brasileiros de Oftalmologia (Impresso)`.

Seslendirme her zaman değerlendirme dönemini içerir; böylece son değerlendirmesi mevcut dört yıllık dönemden daha eski olan bir dergi güncel bir değerlendirmeyle karıştırılmaz.

### 6.2 Çift basış — tam geçmiş raporu

1. Aynı ISSN hâlâ panodayken **NVDA+Shift+Q** tuşlarına (hızlıca) tekrar basın.
2. NVDA, **Qualis Capes geçmişi** raporunu HTML tarama kipinde açar; rapor şunları içerir:

- **dergi başlığı**;
- **ISSN**;
- **değerlendirme alanları** — derginin birden fazla alanı varsa tümü listelenir (en fazla 50; örneğin *Arquivos Brasileiros de Oftalmologia* 20 alanda yer alır);
- **değerlendirme geçmişi**, bulunan her dönem için bir satır: `2010-2012: B1`, `2021-2024: A4`.

3. Raporda alışıldık NVDA tarama kipi tuşlarıyla gezinin: başlıklar için **H**, bağlantılar için **K**, satır satır okumak için ok tuşları. Raporda bir **Kapat** düğmesi ve bir **Kopyala** düğmesi (metni panoya kopyalamak için) bulunur.
4. Geri dönmek için Kapat düğmesi üzerinde **Enter** tuşuna (veya **Escape** tuşuna) basın.

### 6.3 Dönemlerin anlamı

Yerleşik veri tabanı dört değerlendirme dönemini kapsar:

| Dönem | Kapsam |
|---|---|
| 2010-2012 | Kısmi (dergilerin yalnızca bir bölümü yer alır) |
| 2013-2016 | Kısmi |
| 2017-2020 | Kısmi |
| 2021-2024 | Tam değerlendirme (tüm dergiler) |

Derginin en güncel dönemde değerlendirmesi yoksa tek basış yine de bulunan son dönemi açıkça tarih belirterek gösterir — örneğin `Qualis B4 (2010-2012), ...`.

> **İpucu.** İki dergiyi karşılaştırmak için ilk ISSN'yi kopyalayın, **NVDA+Shift+Q** tuşlarına basın, ardından ikinci ISSN'yi kopyalayıp tekrar basın. İkinci basış ilkinden çok kısa süre sonra yapılırsa eklenti bunu çift basış olarak algılar ve ilk derginin raporunu açar; iki basış arasında yeni ISSN'yi kopyalayın (Ctrl+C) — bu işlem sırayı sıfırlar.

### 6.4 Diğer durumlarda sonucun okunması

| Ne olur | Ne duyarsınız |
|---|---|
| Panoda metin yok veya pano okunamıyor | `Pano boş veya geçersiz biçim.` |
| Metinde geçerli kontrol basamağına sahip ISSN yok | `Panoda geçerli bir ISSN bulunamadı.` |
| Geçerli ISSN ancak veri tabanında yok | `ISSN 0000-0000 Qualis veri tabanında bulunamadı.` |
| Dergi bulundu | `Qualis <düzey> (<dönem>), <başlık>` |
| Veri tabanı dizini okunamıyor | `Veri tabanı okunamadı.` (ayrıntılar NVDA günlüğünde) |

## 7. Görme engelli ve az gören kullanıcılar için ipuçları

- Sonuç, NVDA'nın konuşma çıkışı aracılığıyla seslendirilir; bu nedenle her sentezleyiciyle ve her konuşma hızında çalışır.
- Çift basış raporu, NVDA'nın yerel olarak taranabilen bir HTML penceresidir: NVDA ayarlarınıza (noktalama düzeyi, tarama kipi, bağlantıların okunması) uyar.
- Rapordaki **Kopyala** düğmesi metnin tamamını kopyalar; böylece bir e-postaya, rapora veya elektronik tabloya yapıştırabilirsiniz.
- Hiçbir şey saklanmaz: eklenti sorgu geçmişinizi tutmaz ve hiçbir dosya yazmaz.

## 8. Yapılandırma

Ayarlar paneli yoktur: eklentinin yapılandırılacak seçeneği bulunmamaktadır. Kısayol **NVDA menüsü → Tercihler → Girdi Hareketleri → Academic Qualis** konumundan değiştirilebilir.

## 9. Sorun giderme

- **"Pano boş veya geçersiz biçim"** — panoda metin yoktur veya başka bir uygulama panoyu kullanmaktadır. ISSN'yi yeniden kopyalayıp işlemi tekrarlayın.
- **"Panoda geçerli bir ISSN bulunamadı"** — kopyalanan metinde bir ISSN bulunduğundan emin olun; kontrol basamağı doğru olmalıdır (`X` olabilen son basamak). Geçerli bir ISSN örneği: `0004-2749`.
- **"ISSN ... Qualis veri tabanında bulunamadı"** — dergi Qualis kapsamında değerlendirilmemiştir (veya ISSN'si değişmiştir). Dergide basılı olan ISSN'yi veya CAPES/Plataforma Sucupira sayfasını kontrol edin.
- **"Veri tabanı okunamadı"** — eklentinin veri dosyası hasar görmüştür; eklentiyi yeniden yükleyin. Ayrıntılar NVDA günlüğünde görünür (**NVDA menüsü → Araçlar → Günlüğü görüntüle**).
- **Eklenti hiçbir şey söylemiyor** — hareketi **Girdi Hareketleri** altında ve eklentinin **Eklenti Mağazası → Yüklü eklentiler** altında etkin olduğunu doğrulayın.

## 10. Sürüm Geçmişi

### 1.0.0

- İlk sürüm.
- ISO 3297 kontrol basamağı doğrulamalı, ISSN tabanlı Qualis Capes sorgulama.
- En güncel düzey (değerlendirme dönemiyle birlikte) için tek basış, tam geçmiş raporu için çift basış.
- Her derginin değerlendirme alanları listesiyle birlikte yerleşik Qualis 2010-2024 veri tabanı (2021-2024 tam).
- Arayüz ve kılavuz 17 dile çevrildi.

## 11. Gizlilik

Eklenti tamamen çevrimdışı çalışır: yalnızca panoya kopyaladığınız metni ve paketle birlikte gelen yerel veri tabanını okur. İnternete bağlanmaz, veri göndermez ve dosya yazmaz.

## 12. Lisans

GPL v2 — NVDA ile aynı lisans.

## 13. Katkıda Bulunanlar

- Yazar: Melhym Quemel — <mpquemel@gmail.com>
- Veriler: CAPES / Plataforma Sucupira.
