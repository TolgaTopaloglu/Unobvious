"""data.json'daki token sayılarından maliyeti hesaplar, tabloyu yazar ve grafikleri çizer: python charts.py"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
# Claude Opus 5.5 API liste fiyatı, 1 milyon token başına dolar
PRICE = {"girdi": 4, "cache_yazma_5dk": 5, "cache_yazma_1sa": 8, "cache_okuma": 0.2, "cikti": 20}
FILL = {"Unobvious": "url(#g)", "Unobvious + Ponytail": "#ece5d8"}  # diğerleri: kıyas noktası
BASE, INK, MUTED = "#575046", "#ece5d8", "#9a9184"
METRICS = [("Maliyet", lambda a: cost(a["token"]), lambda v: f"${v:.2f}"),
           ("Süre", lambda a: a["sure_sn"], lambda v: f"{v / 60:.1f} dk"),
           ("Çıktı token", lambda a: a["token"]["cikti"], lambda v: f"{v:,}"),
           ("API isteği", lambda a: a["istek"], str)]


def cost(tokens, keys=PRICE):
    return sum(tokens[k] * PRICE[k] for k in keys) / 1e6


def total(run):
    return sum(cost(a["token"]) for a in run["asamalar"])


def chart(runs, kicker, title, out):
    """Dört ölçüyü ilk yönteme göre (%100) çizer. title: satırlar, vurgulu parça *yıldız* arasında."""
    values = [[sum(f(a) for a in r["asamalar"]) for r in runs] for _, f, _ in METRICS]
    scale = 500 / max(v / row[0] for row in values for v in row)
    group = 25 * len(runs) + 24
    bottom = 178 + group * len(METRICS)
    svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{bottom + 76}" viewBox="0 0 960 {bottom + 76}" font-family="ui-monospace,'Cascadia Mono',Consolas,Menlo,monospace">
<defs><linearGradient id="g"><stop stop-color="#7fe0f5"/><stop offset=".5" stop-color="#b69cff"/><stop offset="1" stop-color="#ff9fd6"/></linearGradient></defs>
<rect width="960" height="{bottom + 76}" rx="14" fill="#100f0d"/>
<text x="48" y="52" font-size="14" letter-spacing="3" fill="{MUTED}">{kicker}</text>''']
    for i, line in enumerate(title):
        line = re.sub(r"\*(.+?)\*", r'<tspan fill="url(#g)">\1</tspan>', line)
        svg.append(f'<text x="48" y="{94 + 38 * i}" font-size="29" font-weight="700" fill="{INK}">{line}</text>')
    for m, ((name, _, fmt), row) in enumerate(zip(METRICS, values)):
        top = 170 + group * m
        svg.append(f'<text x="48" y="{top + 12.5 * len(runs) + 2}" font-size="17" font-weight="700" fill="{INK}">{name}</text>')
        for i, (run, v) in enumerate(zip(runs, row)):
            y, w = top + 25 * i, v / row[0] * scale
            svg.append(f'<rect x="210" y="{y}" width="{w:.1f}" height="18" rx="4" fill="{FILL.get(run["yontem"], BASE)}"/>'
                       f'<text x="{222 + w:.1f}" y="{y + 14}" font-size="14" font-weight="{700 if i else 400}" fill="{INK if i else MUTED}">'
                       f'{fmt(v)} · %{v / row[0] * 100:.0f}</text>')
    x = 48
    for run in runs:
        svg.append(f'<rect x="{x}" y="{bottom}" width="14" height="14" rx="3" fill="{FILL.get(run["yontem"], BASE)}"/>'
                   f'<text x="{x + 22}" y="{bottom + 12}" font-size="14" fill="{INK}">{run["yontem"]}</text>')
        x += 56 + 9 * len(run["yontem"])
    svg.append(f'<text x="48" y="{bottom + 46}" font-size="13" fill="{MUTED}">{runs[0]["yontem"]} = %100. Kısa çubuk daha iyi. Her yöntem bir kez çalıştı.</text></svg>')
    (HERE / "img" / out).write_text("\n".join(svg), encoding="utf-8")


if __name__ == "__main__":
    data = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
    # Claude Code'un bu oturum için kendi kaydettiği tutar; fiyatlar değişirse burada patlar
    pro2 = next(r for r in data if r["test"] == "test2" and r["yontem"] == "Unobvious")
    assert abs(total(pro2) - 5.9576946) < 1e-6

    for test, kicker, title in (
        ("test1", "TEST 1 · KAHVE DÜKKÂNI · OPUS 5.5", ["Aynı prompt. *Unobvious*’un maliyeti", "2,7 katına, süresi 7,8 katına çıktı."]),
        ("test2", "TEST 2 · ARAÇ KİRALAMA · OPUS 5.5", ["Aynı prompt. Ponytail, *Unobvious*’un", "maliyetini %23, süresini %53 düşürdü."])):
        runs = [r for r in data if r["test"] == test]
        chart(runs, kicker, title, f"{test}-maliyet.svg")
        print(f"\n{test}\n| Yöntem | Aşama | Maliyet | Süre | API isteği | Çıktı token |\n|---|---|--:|--:|--:|--:|")
        for r in runs:
            rows = r["asamalar"] if len(r["asamalar"]) > 1 else []
            for a in rows:
                print(f"| {r['yontem']} | {a['ad']} | ${cost(a['token']):.2f} | {a['sure_sn'] / 60:.1f} dk | {a['istek']} | {a['token']['cikti']:,} |")
            s = lambda f: sum(f(a) for a in r["asamalar"])
            print(f"| **{r['yontem']}** | **Toplam** | **${total(r):.2f}** | **{s(lambda a: a['sure_sn']) / 60:.1f} dk** | **{s(lambda a: a['istek'])}** | **{s(lambda a: a['token']['cikti']):,}** |")
