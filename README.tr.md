# Unobvious

[English](README.md) | **Türkçe**

Akla ilk gelen fikri eleyen, AI yapımı gibi durmayan web siteleri tasarlayan Claude Code plugin'i.

![Aynı prompt, üç sonuç: sadece prompt, Unobvious, Unobvious + Ponytail](benchmark/img/test2-ilk-ekran.webp)

*Aynı prompt, üç sonuç. Ayrıntılar [karşılaştırma testlerinde](#karşılaştırma-testleri).*

## Nasıl çalışır?

1. **Seni hatırlar.** Tercihlerini ve daha önce kullandığı fikirleri okur, aynısını tekrar etmez.
2. **İlk fikri eler.** Herkesin bulacağı fikri yazar, sonra gerçekten farklı en az iki fikir üretip birini seçer.
3. **Fikri dozunda kullanır.** Fikir ilk ekranı ve iki üç bölümü kurar, kalan bölümler sade kalır.
4. **Gerçek içerikle doldurur.** Lisansı uygun fotoğraf bulur, kaynağını yazar. Bilgi uydurmaz, örnek fiyat ve yorumları "örnek" diye işaretler.
5. **Sonuca bakar.** Siteyi tarayıcıda farklı genişliklerde açar, test listesinden geçirir ve bulduğu hataları düzeltir.

## Kurulum

Claude Code içinde sırayla:

```text
/plugin marketplace add TolgaTopaloglu/Unobvious
```

```text
/plugin install unobvious@unobvious
```

Güncel bir Claude Code gerekir (2.1.334'te denendi). Mesaj kutusunun üstündeki durum şeridi 2.1.273'te yüklenmiyor.

## Kullanım

**1. Siteyi yaptır.** Skill yalnızca bu komutu yazınca çalışır:

```text
/unobvious:unobvious Kadıköy'de küçük bir kahve dükkânı için tek sayfalık site yap
```

**2. İstersen eleştirt.** Bağımsız bir alt ajan biten sayfayı inceler ve sorunları raporlar. Onayın olmadan bir şey değiştirmez:

```text
/unobvious:design-critic
```

**3. Beğendiğini söyle.** Geri bildirimin `~/.claude/unobvious/preferences.md` dosyasına eklenir, sonraki siteler ona göre başlar.

### Ponytail ile birlikte

[Ponytail](https://github.com/DietrichGebert/ponytail), Claude'un daha az kod yazmasını sağlayan ayrı bir plugin'dir. Zorunlu değildir. Testimizde Unobvious'un maliyetini ve süresini düşürdü. Kuruluysa siteyi yaptırmadan önce aç:

```text
/ponytail:ponytail full
```

## Karşılaştırma testleri

Her testte bütün yöntemler aynı promptu aldı. Her yöntem ayrı bir oturumda, Claude Opus 5.5 ve medium effort ile bir kez çalıştı (3 Aralık 2026).

![Yöntemler. Sadece prompt: hiçbir skill kullanılmadı. Prompt + Unslop: site skill'siz yapıldı, sonra Unslop ile AI izleri temizlendi. Unobvious: site bu plugin ile yapıldı. Unobvious + Ponytail: site bu plugin ile, Ponytail açıkken yapıldı](benchmark/img/yontemler-tablo.svg)

Kullanılan diğer plugin'ler: [Unslop](https://github.com/heydamir/unslop), [Ponytail](https://github.com/DietrichGebert/ponytail).

### Özet

![Özet tablosu. Kahve dükkânı: Prompt + Unslop 2.13 dolar, 4.4 dk; Unobvious ilk sürüm 3.51 dolar, 21.2 dk; düzeltilmiş hâli 5.73 dolar, 34.3 dk. Araç kiralama: Sadece prompt 3.33 dolar, 10.5 dk; Unobvious 5.96 dolar, 34.5 dk; Unobvious + Ponytail 4.57 dolar, 16.2 dk](benchmark/img/ozet-tablo.svg)

"Düzeltilmiş hâli", tasarım eleştirmeninin raporundan sonra yapılan iki düzeltme turunu da içerir.

- **Unobvious daha pahalı ve daha yavaş.** Test 2'de sadece promptun 1,8 katı tuttu. Karşılığında farklı bir fikir ve gerçek fotoğraflar geldi.
- **Ponytail farkı azalttı.** Test 2'de Unobvious'un maliyetini %23, süresini %53 düşürdü.

### Test 1: Lale Kahve

Tek sayfalık kahve dükkânı sitesi. Lale Kahve kurgusaldır; adı, adresi ve Instagram hesabı örnektir, gerçek bir işletmeyle ilgisi yoktur.

![Test 1 ilk ekran: solda Prompt + Unslop, sağda Unobvious](benchmark/img/test1-ilk-ekran.webp)

Ekran görüntüleri sitelerin son hâlidir. Unobvious tarafı, eleştirmen raporundan sonra iki düzeltme turu daha aldı.

<details><summary>Prompt</summary>

> Kadıköy'de "Lale Kahve" adında küçük bir üçüncü dalga kahve dükkanı için tek sayfalık bir web sitesi yap.
>
> Bildiklerim:
> - 2021'de açıldı, kendi kavurmamızı yapıyoruz, filtre kahve ve espresso bazlı içecekler var
> - Adres: Moda Cad. No: 12, Kadıköy / İstanbul, her gün 08:00-20:00
> - Instagram: @lalekahve
> - Ziyaretçinin dükkana gelmesini ve çekirdek siparişi için WhatsApp'tan yazmasını istiyoruz
>
> Logo, fotoğraf ve müşteri yorumu yok. Sade HTML/CSS olsun.
> Kararları sen ver, bana soru sorma.

</details>

<details><summary>Tam sayfa görüntüsü</summary>

![Test 1 tam sayfa: solda Prompt + Unslop, sağda Unobvious](benchmark/img/test1-tam-sayfa.webp)

</details>

#### Maliyet ve süre

![Test 1 maliyet, süre, çıktı token ve API isteği grafiği. Maliyet: Prompt + Unslop 2.13 dolar, Unobvious 5.73 dolar](benchmark/img/test1-maliyet.svg)

![Test 1 aşama aşama maliyet tablosu. Sayıların metin hâli "Nasıl ölçüldü?" bölümünde](benchmark/img/test1-tablo.svg)

### Test 2: Premium araç kiralama

Arama, filtre, araç özellikleri, sigorta ve rezervasyon akışı olan site. Üç yöntem de tek promptla, düzeltme turu olmadan çalıştı. İlk ekranlar [sayfanın başında](#unobvious).

**Araç listesi**

![Test 2 araç listesi: sadece prompt, Unobvious, Unobvious + Ponytail](benchmark/img/test2-arac-listesi.webp)

**Araç detayı (Porsche 911)**

![Test 2 araç detayı: sadece prompt, Unobvious, Unobvious + Ponytail](benchmark/img/test2-arac-detayi.webp)

**Rezervasyon**

![Test 2 rezervasyon: sadece prompt, Unobvious, Unobvious + Ponytail](benchmark/img/test2-rezervasyon.webp)

<details><summary>Prompt</summary>

> Create a premium car rental website where users can search available vehicles by location, pickup date, return date, and vehicle category. Include car listings, filters, vehicle specifications, pricing, insurance options, and a reservation checkout process.

</details>

<details><summary>Tam sayfa görüntüsü</summary>

![Test 2 tam sayfa: sadece prompt, Unobvious, Unobvious + Ponytail](benchmark/img/test2-tam-sayfa.webp)

</details>

#### Maliyet ve süre

![Test 2 maliyet, süre, çıktı token ve API isteği grafiği. Maliyet: sadece prompt 3.33 dolar, Unobvious 5.96 dolar, Unobvious + Ponytail 4.57 dolar](benchmark/img/test2-maliyet.svg)

![Test 2 maliyet tablosu. Sayıların metin hâli "Nasıl ölçüldü?" bölümünde](benchmark/img/test2-tablo.svg)

Ponytail oturumu önbellek boşken başladı ve diğerlerinin önbellekten okuduğu 40.974 token'ı yeniden yazdı. Bu fark ($0.32) çıkarılınca maliyeti $4.25 olur, Unobvious'a göre düşüş de %23 yerine %29.

### Nasıl ölçüldü?

- **Tek deneme:** Her yöntem bir kez çalıştı. Aynı prompt tekrar çalışınca maliyet ve tasarım değişir; sonuçlar örnektir, ortalama değil.
- **Maliyet:** Oturum kayıtlarındaki token sayıları ile Claude Opus 5.5 API liste fiyatından hesaplandı; alt ajan dahildir. Abonelikte ödenen tutar değildir. 1M token fiyatları: girdi $4, çıktı $20, önbellek okuma $0.20, 5 dakikalık önbellek yazma $5, 1 saatlik önbellek yazma $8.
- **Hata payı:** Claude Code'un kendi kaydettiği toplam, test 2'deki Unobvious oturumunda bu hesapla aynı. Üç oturumda, kayıtta görünmeyen istekler yüzünden $0.17 ile $0.32 arası daha yüksek. Ponytail oturumunda böyle bir kayıt yok.
- **Süre:** Claude'un çalıştığı zamandır, kullanıcının mesajları arasındaki bekleme sayılmaz.
- **Ponytail:** "Unobvious + Ponytail" dışındaki oturumlarda kapalıydı.
- **Görüntüler:** 1440 px genişlikte Chrome ile alındı. Mobil görünüm karşılaştırılmadı.
- **Ad ve dil:** Testler sırasında plugin'in adı `pro-web-design` idi (sürüm 0.3.0) ve talimatları Türkçeydi. Tablolarda ve görsellerde yeni adıyla geçiyor. Talimatlar 0.5.0'dan beri İngilizce; kahve dükkânı promptuyla yapılan kontrolde önceki gibi çalıştı, ama karşılaştırma testleri tekrarlanmadı.

<details><summary>Tabloların metin hâli</summary>

**1. Kahve dükkânı**

| Yöntem | Aşama | Maliyet | Süre | Çıktı token | API isteği |
|---|---|--:|--:|--:|--:|
| Prompt + Unslop | Prompt | $1.09 | 2.5 dk | 14,590 | 8 |
| Prompt + Unslop | Unslop turu | $1.03 | 1.9 dk | 10,776 | 9 |
| Prompt + Unslop | Toplam | $2.13 | 4.4 dk | 25,366 | 17 |
| Unobvious | İlk sürüm | $3.51 | 21.2 dk | 51,596 | 26 |
| Unobvious | Tasarım eleştirmeni | $0.93 | 2.8 dk | 18,536 | 10 |
| Unobvious | Düzeltme turları | $1.28 | 10.3 dk | 17,144 | 8 |
| Unobvious | Toplam | $5.73 | 34.3 dk | 87,276 | 44 |

**2. Araç kiralama**

| Yöntem | Aşama | Maliyet | Süre | Çıktı token | API isteği |
|---|---|--:|--:|--:|--:|
| Sadece prompt | Tek tur | $3.33 | 10.5 dk | 72,057 | 15 |
| Unobvious | Tek tur | $5.96 | 34.5 dk | 119,157 | 34 |
| Unobvious + Ponytail | Tek tur | $4.57 | 16.2 dk | 87,000 | 20 |

</details>

Token sayıları [data.json](benchmark/data.json) içinde. `python benchmark/charts.py` tabloları ve grafikleri iki dilde yeniden üretir.

## Gelecek planı

**Kendi token ve süre optimizasyonu.** İleride Unobvious'a, Ponytail'in yaptığına benzer yerleşik bir optimizasyon sistemi eklemek istiyorum. Amaç, tasarım kalitesini düşürmeden daha az token harcamak ve siteyi daha kısa sürede bitirmek. Henüz yapılmadı. O zamana kadar [Ponytail ile birlikte](#ponytail-ile-birlikte) kullanılabilir.

## Fotoğraflar

Testlerdeki siteler kurgusal demodur. Fotoğraflar sitelerde kırpıldı veya düzenlendi. İsim belirtmeyi şart koşan lisanslardaki fotoğrafların sahipleri:

- **Test 1:** Bex Walton ([CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)), A. Savin ([Free Art License](https://artlibre.org/licence/lal/en/))
- **Test 2, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/):** Alexander Migl, Dinkun Chen, JoachimKohler-HB, Ethan Llamas, LuvsMG481, Thesupermat, Dosseman, REHBER0770
- **Test 2, diğer:** Huseyinakbas63 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), Shadowgate ([CC BY 2.0](https://creativecommons.org/licenses/by/2.0/))

Tam liste ve kaynak bağlantıları, isim şartı olmayan fotoğraflarla birlikte [CREDITS.md](benchmark/CREDITS.md) içinde.

## Lisans

Plugin'in kodu ve metinleri [MIT](LICENSE) lisanslıdır. `benchmark/img/` içindeki ekran görüntüleri (`.webp`) bunun dışındadır: içlerindeki fotoğraflar kendi lisanslarına tabidir, ayrıntılar [CREDITS.md](benchmark/CREDITS.md) içinde.
