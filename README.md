# Unobvious

Akla ilk gelen fikri eleyen, AI yapımı gibi durmayan web siteleri tasarlayan Claude Code plugin'i.

![Test 2 ilk ekran: ponytail + Unobvious, Unobvious, sadece prompt](benchmark/img/test2-ilk-ekran.webp)

## Ne yapar?

- **İlk fikri eler.** Önce herkesin bulacağı fikri yazar, sonra gerçekten farklı en az iki fikir üretip birini seçer.
- **Fikri dozunda kullanır.** Fikir ilk ekranı ve iki üç bölümü kurar, kalanlar sade kalır.
- **Bilgi uydurmaz.** Örnek fiyat ve yorumları sayfada "örnek" diye işaretler.
- **Gerçek görsel kullanır.** Fotoğraf yoksa lisansı uygun stok fotoğraf bulur ve kaynağını yazar.
- **Zevkini hatırlar.** Tercihlerini ve daha önce kullandığı fikirleri `~/.claude/unobvious/` klasöründe tutar, aynısını tekrar etmez.
- **Sonuca bakar.** Siteyi tarayıcıda farklı genişliklerde açar ve kısa bir test listesinden geçirir.

## Kurulum

Claude Code içinde:

```text
/plugin marketplace add TolgaTopaloglu/Unobvious
/plugin install unobvious@unobvious
```

Güncel bir Claude Code gerekir (2.1.334'te denendi). Mesaj kutusunun üstündeki durum şeridi 2.1.273'te yüklenmiyor.

## Kullanım

Skill yalnızca komutu yazınca çalışır:

```text
/unobvious:unobvious Kadıköy'de küçük bir kahve dükkânı için tek sayfalık site yap
```

Biten sayfayı bağımsız bir alt ajana inceletmek için:

```text
/unobvious:design-critic
```

# Karşılaştırma testleri

Testler sırasında plugin'in adı `pro-web-design` idi (sürüm 0.3.0). Aşağıdaki tablolarda ve görsellerde yeni adıyla geçiyor.

Aynı prompt, farklı skill'ler. Her yöntem ayrı bir Claude Code oturumunda çalıştı (Claude Opus 5.5, effort medium, 3 Aralık 2026).

| Test | Yöntem | Ölçülen maliyet | Düzeltilmiş maliyet | Süre (ölçülen) |
|---|---|--:|--:|--:|
| 1. Kahve dükkânı | Prompt + unslop | **$2.13** | $2.13 | 4.4 dk |
| | Unobvious (eleştirmen ve düzeltmeler dahil) | **$5.73** | $3.51 | 34.3 dk |
| 2. Araç kiralama | Sadece prompt | **$3.33** | $3.33 | 10.5 dk |
| | ponytail + Unobvious | **$4.57** | $4.25 | 16.2 dk |
| | Unobvious | **$5.96** | $5.96 | 34.5 dk |

Düzeltilmiş maliyet, oturumlar arasındaki iki eşitsizliği çıkarır:

- **Test 1, Unobvious:** eleştirmen ($0.93) ve düzeltme turları ($1.28) sayılmadı, yalnızca ilk sürüm kaldı. Ekran görüntüleri ise düzeltmelerden sonraki, $5.73 tutan hali gösterir.
- **Test 2, ponytail + Unobvious:** oturum cache boşken başladı. Diğerlerinin cache'ten okuduğu 40.974 token'ı yeniden yazdı: 40.974 × ($8 − $0.20) / 1M = $0.32.

Grafikler ve aşağıdaki tablolar ölçülen maliyeti gösterir.

## Test 1: Lale Kahve

Tek sayfalık kahve dükkânı sitesi. Prompt + unslop ile Unobvious karşılaştırması.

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

![Test 1 ilk ekran: solda prompt + unslop, sağda Unobvious](benchmark/img/test1-ilk-ekran.webp)

<details><summary>Tam sayfa</summary>

![Test 1 tam sayfa: solda prompt + unslop, sağda Unobvious](benchmark/img/test1-tam-sayfa.webp)

</details>

### Maliyet

![Test 1 maliyet grafiği: prompt + unslop 2.13 dolar, Unobvious 5.73 dolar](benchmark/img/test1-maliyet.png)

| Yöntem | Aşama | Maliyet | Süre | API isteği | Çıktı token |
|---|---|--:|--:|--:|--:|
| Prompt + unslop | Prompt | $1.09 | 2.5 dk | 8 | 14,590 |
| | unslop turu | $1.03 | 1.9 dk | 9 | 10,776 |
| | **Toplam** | **$2.13** | **4.4 dk** | **17** | **25,366** |
| Unobvious | İlk sürüm | $3.51 | 21.2 dk | 26 | 51,596 |
| | Tasarım eleştirmeni | $0.93 | 2.8 dk | 10 | 18,536 |
| | Düzeltme turları | $1.28 | 10.3 dk | 8 | 17,144 |
| | **Toplam** | **$5.73** | **34.3 dk** | **44** | **87,276** |

Ekran görüntüleri oturumların son halidir. Unobvious tarafı eleştirmen raporundan sonra iki düzeltme turu daha aldı; eleştirmensiz ilk sürümün maliyeti $3.51.

## Test 2: premium araç kiralama

Arama, filtre, araç özellikleri, sigorta ve rezervasyon akışı olan site. Üç yöntem de tek promptla, düzeltme turu olmadan çalıştı.

<details><summary>Prompt</summary>

> Create a premium car rental website where users can search available vehicles by location, pickup date, return date, and vehicle category. Include car listings, filters, vehicle specifications, pricing, insurance options, and a reservation checkout process.

</details>

**İlk ekran**

![Test 2 ilk ekran: ponytail + Unobvious, Unobvious, sadece prompt](benchmark/img/test2-ilk-ekran.webp)

**Araç listesi**

![Test 2 araç listesi: ponytail + Unobvious, Unobvious, sadece prompt](benchmark/img/test2-arac-listesi.webp)

**Araç detayı (Porsche 911)**

![Test 2 araç detayı: ponytail + Unobvious, Unobvious, sadece prompt](benchmark/img/test2-arac-detayi.webp)

**Rezervasyon**

![Test 2 rezervasyon: ponytail + Unobvious, Unobvious, sadece prompt](benchmark/img/test2-rezervasyon.webp)

<details><summary>Ana sayfa, tam boy</summary>

![Test 2 tam sayfa: ponytail + Unobvious, Unobvious, sadece prompt](benchmark/img/test2-tam-sayfa.webp)

</details>

### Maliyet

![Test 2 maliyet grafiği: ponytail + Unobvious 4.57 dolar, Unobvious 5.96 dolar, sadece prompt 3.33 dolar](benchmark/img/test2-maliyet.png)

| Yöntem | Maliyet | Süre | API isteği | Çıktı token |
|---|--:|--:|--:|--:|
| ponytail + Unobvious | **$4.57** | 16.2 dk | 20 | 87,000 |
| Unobvious | **$5.96** | 34.5 dk | 34 | 119,157 |
| Sadece prompt | **$3.33** | 10.5 dk | 15 | 72,057 |

Ponytail eklemek Unobvious'un ölçülen maliyetini %23, süresini %53 düşürdü. Cache farkı çıkarılınca maliyet düşüşü %29 olur ($4.25).

## Nasıl ölçüldü

- Maliyet, oturum kayıtlarındaki token sayıları ile Claude Opus 5.5 API liste fiyatından hesaplandı (1M token: girdi $4, çıktı $20, cache okuma $0.20, 5 dk cache yazma $5, 1 saat cache yazma $8). Abonelikte ödenen tutar değildir.
- Alt ajan (tasarım eleştirmeni) dahildir. Claude Code'un kendi kaydettiği toplam, test 2'deki Unobvious oturumunda bu hesapla aynı; üç oturumda ise oturum kaydında görünmeyen istekler yüzünden $0.17 ile $0.32 arası daha yüksek. Ponytail oturumunda böyle bir kayıt yok.
- Süre, Claude'un çalıştığı zamandır; kullanıcının mesajları arasındaki bekleme sayılmaz.
- Ponytail, "ponytail + Unobvious" dışındaki oturumlarda kapatıldı.
- Ekran görüntüleri 1440 px genişlikte Chrome ile alındı. Mobil görünüm karşılaştırılmadı.
- **Her yöntem bir kez çalıştı.** Aynı prompt tekrar çalışınca maliyet ve tasarım değişir; sonuçlar örnektir, ortalama değil.

Token sayıları [data.json](benchmark/data.json) içinde. `python benchmark/charts.py` tabloları ve grafikleri yeniden üretir (matplotlib gerekir). Siteler kurgusal demodur; fotoğraf kaynakları [CREDITS.md](benchmark/CREDITS.md) içinde.
