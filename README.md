# Unobvious

**English** | [Türkçe](README.tr.md)

A Claude Code plugin that rejects the first obvious idea and designs websites that don't look AI-made.

![Same prompt, three results: prompt only, Unobvious, Unobvious + Ponytail](benchmark/img/test2-ilk-ekran-en.webp)

*Same prompt, three results. Details in the [comparison tests](#comparison-tests).*

## How it works

1. **It remembers you.** It reads your preferences and the ideas it used before, and doesn't repeat them.
2. **It drops the first idea.** It writes down the idea anyone would find, then comes up with at least two genuinely different ones and picks one.
3. **It uses the idea in measure.** The idea shapes the first screen and two or three sections; the rest stays plain.
4. **It fills the page with real content.** It finds properly licensed photos and credits them. It never invents facts and marks sample prices and reviews as "sample".
5. **It checks the result.** It opens the site in a browser at several widths, runs it through a test checklist and fixes what it finds.

## Installation

In Claude Code, one after the other:

```text
/plugin marketplace add TolgaTopaloglu/Unobvious
```

```text
/plugin install unobvious@unobvious
```

Needs a recent Claude Code (tested on 2.1.334). The status band above the message box doesn't load on 2.1.273.

## Usage

**1. Have it build the site.** The skill runs only when you type this command:

```text
/unobvious:unobvious Make a one-page site for a small coffee shop in Kadıköy
```

The site and the report come in the language you write in.

**2. Get a critique if you like.** An independent subagent reviews the finished page and reports problems. It changes nothing without your approval:

```text
/unobvious:design-critic
```

**3. Say what you liked.** Your feedback is added to `~/.claude/unobvious/preferences.md`, and the next sites start from it.

### With Ponytail

[Ponytail](https://github.com/DietrichGebert/ponytail) is a separate plugin that makes Claude write less code. It's optional. In our test it lowered Unobvious's cost and time. If you have it installed, turn it on before asking for the site:

```text
/ponytail:ponytail full
```

## Comparison tests

In each test every method got the same prompt. Each method ran once, in its own session, with Claude Opus 5.5 at medium effort (December 3, 2026).

![Methods. Prompt only: no skill used. Prompt + Unslop: site made without a skill, then cleaned of AI traces with Unslop. Unobvious: site made with this plugin. Unobvious + Ponytail: site made with this plugin, with Ponytail on](benchmark/img/yontemler-tablo-en.svg)

Other plugins used: [Unslop](https://github.com/heydamir/unslop), [Ponytail](https://github.com/DietrichGebert/ponytail).

### Summary

![Summary table. Coffee shop: Prompt + Unslop $2.13, 4.4 min; Unobvious first version $3.51, 21.2 min; after fixes $5.73, 34.3 min. Car rental: Prompt only $3.33, 10.5 min; Unobvious $5.96, 34.5 min; Unobvious + Ponytail $4.57, 16.2 min](benchmark/img/ozet-tablo-en.svg)

"After fixes" also includes the two fix rounds made after the design critic's report.

- **Unobvious is more expensive and slower.** In test 2 it cost 1.8× as much as the prompt alone. In return it brought a different idea and real photos.
- **Ponytail narrowed the gap.** In test 2 it cut Unobvious's cost by 23% and its time by 53%.

### Test 1: Lale Kahve

A one-page site for a coffee shop. Lale Kahve is fictional; its name, address and Instagram account are examples and have nothing to do with a real business. The sites are in Turkish because the prompt was.

![Test 1 first screen: Prompt + Unslop on the left, Unobvious on the right](benchmark/img/test1-ilk-ekran.webp)

The screenshots show the final version of each site. The Unobvious site got two more fix rounds after the critic's report.

<details><summary>Prompt (in Turkish, with translation)</summary>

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

Translation:

> Make a one-page website for a small third-wave coffee shop called "Lale Kahve" in Kadıköy.
>
> What I know:
> - Opened in 2021, we roast our own beans, we serve filter coffee and espresso-based drinks
> - Address: Moda Cad. No: 12, Kadıköy / Istanbul, every day 08:00-20:00
> - Instagram: @lalekahve
> - We want visitors to come to the shop and to message us on WhatsApp to order beans
>
> No logo, photos or customer reviews. Keep it plain HTML/CSS.
> You make the decisions, don't ask me questions.

</details>

<details><summary>Full-page screenshot</summary>

![Test 1 full page: Prompt + Unslop on the left, Unobvious on the right](benchmark/img/test1-tam-sayfa.webp)

</details>

#### Cost and time

![Test 1 chart of cost, time, output tokens and API requests. Cost: Prompt + Unslop $2.13, Unobvious $5.73](benchmark/img/test1-maliyet-en.svg)

![Test 1 cost table by stage. The numbers as text are under "How it was measured"](benchmark/img/test1-tablo-en.svg)

### Test 2: Premium car rental

A site with search, filters, vehicle specs, insurance and a booking flow. All three methods ran from a single prompt with no fix rounds. The first screens are at the [top of the page](#unobvious).

**Car list**

![Test 2 car list: prompt only, Unobvious, Unobvious + Ponytail](benchmark/img/test2-arac-listesi-en.webp)

**Car details (Porsche 911)**

![Test 2 car details: prompt only, Unobvious, Unobvious + Ponytail](benchmark/img/test2-arac-detayi-en.webp)

**Booking**

![Test 2 booking: prompt only, Unobvious, Unobvious + Ponytail](benchmark/img/test2-rezervasyon-en.webp)

<details><summary>Prompt</summary>

> Create a premium car rental website where users can search available vehicles by location, pickup date, return date, and vehicle category. Include car listings, filters, vehicle specifications, pricing, insurance options, and a reservation checkout process.

</details>

<details><summary>Full-page screenshot</summary>

![Test 2 full page: prompt only, Unobvious, Unobvious + Ponytail](benchmark/img/test2-tam-sayfa-en.webp)

</details>

#### Cost and time

![Test 2 chart of cost, time, output tokens and API requests. Cost: prompt only $3.33, Unobvious $5.96, Unobvious + Ponytail $4.57](benchmark/img/test2-maliyet-en.svg)

![Test 2 cost table. The numbers as text are under "How it was measured"](benchmark/img/test2-tablo-en.svg)

The Ponytail session started with an empty cache and rewrote 40,974 tokens that the others read from cache. Without that difference ($0.32) its cost would be $4.25, and the drop compared with Unobvious 29% instead of 23%.

### How it was measured

- **Single run:** Each method ran once. Running the same prompt again changes the cost and the design; the results are examples, not averages.
- **Cost:** Calculated from the token counts in the session logs at the Claude Opus 5.5 API list price, subagents included. It's not what a subscription pays. Prices per 1M tokens: input $4, output $20, cache read $0.20, 5-minute cache write $5, 1-hour cache write $8.
- **Margin of error:** For the Unobvious session in test 2, Claude Code's own recorded total matches this calculation. For three sessions it is $0.17 to $0.32 higher, because of requests missing from the logs. The Ponytail session has no such record.
- **Time:** The time Claude was working; waiting between the user's messages isn't counted.
- **Ponytail:** Off in every session except "Unobvious + Ponytail".
- **Screenshots:** Taken with Chrome at 1440 px wide. Mobile views weren't compared.
- **Name and language:** During the tests the plugin was called `pro-web-design` (version 0.3.0) and its instructions were in Turkish. Tables and images use the new name. The instructions have been in English since 0.5.0; a check with the coffee shop prompt worked as before, but the comparison tests weren't repeated.

<details><summary>The tables as text</summary>

**1. Coffee shop**

| Method | Stage | Cost | Time | Output tokens | API requests |
|---|---|--:|--:|--:|--:|
| Prompt + Unslop | Prompt | $1.09 | 2.5 min | 14,590 | 8 |
| Prompt + Unslop | Unslop pass | $1.03 | 1.9 min | 10,776 | 9 |
| Prompt + Unslop | Total | $2.13 | 4.4 min | 25,366 | 17 |
| Unobvious | First version | $3.51 | 21.2 min | 51,596 | 26 |
| Unobvious | Design critic | $0.93 | 2.8 min | 18,536 | 10 |
| Unobvious | Fix rounds | $1.28 | 10.3 min | 17,144 | 8 |
| Unobvious | Total | $5.73 | 34.3 min | 87,276 | 44 |

**2. Car rental**

| Method | Stage | Cost | Time | Output tokens | API requests |
|---|---|--:|--:|--:|--:|
| Prompt only | Single run | $3.33 | 10.5 min | 72,057 | 15 |
| Unobvious | Single run | $5.96 | 34.5 min | 119,157 | 34 |
| Unobvious + Ponytail | Single run | $4.57 | 16.2 min | 87,000 | 20 |

</details>

The token counts are in [data.json](benchmark/data.json). `python benchmark/charts.py` regenerates the tables and charts in both languages.

## Roadmap

**Built-in token and time optimization.** I'd like to add an optimization system to Unobvious, similar to what Ponytail does. The goal is to spend fewer tokens and finish sites faster without lowering design quality. It isn't built yet. Until then you can use it [with Ponytail](#with-ponytail).

## Photos

The sites in the tests are fictional demos. Photos were cropped or edited on the sites. Owners of photos whose licenses require attribution:

- **Test 1:** Bex Walton ([CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)), A. Savin ([Free Art License](https://artlibre.org/licence/lal/en/))
- **Test 2, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/):** Alexander Migl, Dinkun Chen, JoachimKohler-HB, Ethan Llamas, LuvsMG481, Thesupermat, Dosseman, REHBER0770
- **Test 2, other:** Huseyinakbas63 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), Shadowgate ([CC BY 2.0](https://creativecommons.org/licenses/by/2.0/))

The full list with source links, including photos without an attribution requirement, is in [CREDITS.md](benchmark/CREDITS.md) (in Turkish).

## License

The plugin's code and text are licensed under [MIT](LICENSE). The screenshots in `benchmark/img/` (`.webp`) are excluded: the photos in them keep their own licenses, see [CREDITS.md](benchmark/CREDITS.md).
