---
name: design-critic
description: Bitmiş web sayfasını bağımsız eleştirmen alt ajanla incelet. Sadece kullanıcı /unobvious:design-critic yazınca çalışır.
argument-hint: "[sonnet|opus|haiku|fable] (boş = açık olan model)"
disable-model-invocation: true
---

# /design-critic

Kullanıcının verdiği argüman: `$ARGUMENTS`

1. **Modeli belirle:**
   - Argüman `sonnet`, `opus`, `haiku` veya `fable` ise alt ajanı o modelle başlat (`model` parametresi).
   - Argüman boşsa `model` parametresini **hiç verme**; alt ajan bu oturumda açık olan modeli kullanır.
   - Başka bir şey yazılmışsa kullanıcıya geçerli seçenekleri söyle ve açık olan modelle devam et.

2. **Sayfayı bul:** Bu oturumda üzerinde çalışılan sayfanın adresini kullan
   (çalışan dev server veya HTML dosyası). Bulamazsan kullanıcıya sor.

3. **Alt ajanı başlat:** `unobvious:design-critic` ajan tipini kullan. Göreve şunları yaz:
   - Sayfanın adresi
   - Proje kökündeki `design-notes.md` yolu (varsa)
   - Sayfanın amacı ve hedef kitlesi (bir cümle)
   - Bu skill'in klasörüne göre `../unobvious/checklist.md` dosyasının **tam (mutlak) yolu**

   Bu komut sırasında ana ajan ekran görüntüsü almaz ve kendi görsel test sonucunu alt ajana yazmaz; eleştiri bağımsız kalsın.

4. **Raporu göster:** Alt ajanın raporunu kullanıcıya olduğu gibi aktar, en başa hangi modelin kullanıldığını yaz.
   Ardından hangi sorunların düzeltileceğini kullanıcıya sor. **Onay almadan düzeltme yapma.**
