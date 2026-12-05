"""data.json'daki token sayılarından maliyeti hesaplar, grafikleri ve tabloları Türkçe ve İngilizce (-en) çizer, tabloların metin hâlini yazar: python charts.py"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
# Claude Opus 5.5 API liste fiyatı, 1 milyon token başına dolar
PRICE = {"girdi": 4, "cache_yazma_5dk": 5, "cache_yazma_1sa": 8, "cache_okuma": 0.2, "cikti": 20}
COLOR = {"Unobvious": "#4c9dff", "Unobvious + Ponytail": "#f0883e"}  # diğerleri: kıyas noktası
BASE, BG, BAND, LINE = "#656c76", "#161b22", "#21262d", "#30363d"
INK, MUTED = "#f0f6fc", "#9198a1"
LANG = "tr"
# İngilizce sürüm: Türkçe metin -> İngilizce; listede olmayan metin olduğu gibi kalır
EN = {"Maliyet": "Cost", "Süre": "Time", "Çıktı token": "Output tokens", "API isteği": "API requests", "Yöntem": "Method",
      "Aşama": "Stage", "Test": "Test", "Ne demek?": "What it means", "Sadece prompt": "Prompt only", "Unslop turu": "Unslop pass",
      "İlk sürüm": "First version", "Tasarım eleştirmeni": "Design critic", "Düzeltme turları": "Fix rounds", "Toplam": "Total",
      "Tek tur": "Single run", "1. Kahve dükkânı": "1. Coffee shop", "2. Araç kiralama": "2. Car rental",
      "Hiçbir skill kullanılmadı": "No skill used", "Site bu plugin ile yapıldı": "Site made with this plugin",
      "Site skill’siz yapıldı, sonra Unslop ile AI izleri temizlendi": "Site made without a skill, then cleaned of AI traces with Unslop",
      "Site bu plugin ile, Ponytail açıkken yapıldı": "Site made with this plugin, with Ponytail on"}


def tr(value):
    return EN.get(value, value) if LANG == "en" else value


METRICS = [("Maliyet", lambda a: cost(a["token"]), lambda v: f"${v:.2f}"),
           ("Süre", lambda a: a["sure_sn"], lambda v: f"{v / 60:.1f} {'min' if LANG == 'en' else 'dk'}"),
           ("Çıktı token", lambda a: a["token"]["cikti"], lambda v: f"{v:,}"),
           ("API isteği", lambda a: a["istek"], str)]


def cost(tokens, keys=PRICE):
    return sum(tokens[k] * PRICE[k] for k in keys) / 1e6


def total(run):
    return sum(cost(a["token"]) for a in run["asamalar"])


def card(height, body, out):
    out = out.replace(".svg", "-en.svg") if LANG == "en" else out
    (HERE / "img" / out).write_text(
        f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" viewBox="0 0 960 {height}" font-family="Bahnschrift,'DIN Alternate','Avenir Next','Segoe UI',system-ui,sans-serif">
<rect width="960" height="{height}" rx="10" fill="{BG}"/>
''' + "\n".join(body) + "\n</svg>\n", encoding="utf-8", newline="\n")


def text(x, y, value, size=16, fill=INK, bold=False, end=False):
    weight, anchor, value = 700 if bold else 400, "end" if end else "start", tr(value)
    return f'<text x="{x:.1f}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{value}</text>'


def bar(x, y, w, h, color):
    return f'<path d="M{x} {y}h{w - 4:.1f}a4 4 0 0 1 4 4v{h - 8}a4 4 0 0 1 -4 4h-{w - 4:.1f}z" fill="{color}"/>'


def chart(runs, title, out):
    """Her ölçü ayrı panelde, kendi biriminde ve sıfırdan başlar. title: vurgulu parça [renk|metin] biçiminde."""
    panel = 50 + 48 * len(runs)
    body = [text(40, 58 + 36 * i, re.sub(r"\[(.+?)\|(.+?)\]", r'<tspan fill="\1">\2</tspan>', line), 29, bold=True)
            for i, line in enumerate(title)]
    for m, (name, f, fmt) in enumerate(METRICS):
        x, y = 40 + 460 * (m % 2), 128 + (panel + 26) * (m // 2)
        values = [sum(f(a) for a in r["asamalar"]) for r in runs]
        body += [f'<path d="M{x} {y}h420" stroke="{LINE}"/>', text(x, y + 30, name, 19, bold=True)]
        for i, (run, v) in enumerate(zip(runs, values)):
            top, w = y + 48 + 48 * i, v / max(values) * 240
            times = (f"{v / values[0]:.1f}×" if LANG == "en" else f"{v / values[0]:.1f} kat".replace(".", ",")) if i else ""
            body += [text(x, top + 9, tr(run["yontem"]), 14, MUTED), bar(x, top + 18, w, 16, COLOR.get(run["yontem"], BASE)),
                     text(x + w + 10, top + 32, f'{fmt(v)}<tspan font-size="14" font-weight="400" fill="{MUTED}" dx="8">{times.strip()}</tspan>', 18, bold=True)]
    bottom = 128 + 2 * (panel + 26)
    note = (f"Shorter bars are better. “×” values are relative to {tr(runs[0]['yontem'])}. Each method ran once." if LANG == "en" else
            f"Kısa çubuk daha iyi. “Kat” değerleri {runs[0]['yontem']} yöntemine göre. Her yöntem bir kez çalıştı.")
    body.append(text(40, bottom + 14, note, 14, MUTED))
    card(bottom + 40, body, out)


def table(head, columns, groups, out):
    """groups: (başlık, satırlar); satır: (ad, renk, kalın mı, değerler). columns: (ad, sağ kenar, biçim, çubuk genişliği)."""
    body = [text(40, 40, head[0], 15, MUTED), text(240, 40, head[1], 15, MUTED)]
    body += [text(right, 40, name, 15, MUTED, end=True) for name, right, _, _ in columns]
    peak = [max(row[3][c] for _, rows in groups for row in rows) for c in range(len(columns))]
    y = 60
    for name, rows in groups:
        body.append(f'<path d="M0 {y}h960" stroke="{LINE}"/>')
        for i, (label, color, bold, values) in enumerate(rows):
            if bold and len(rows) > 1:
                body.append(f'<rect x="220" y="{y}" width="740" height="44" fill="{BAND}"/>')
            if i == 0:
                body.append(text(40, y + 28, name, 17, bold=True))
            body.append(text(240, y + 28, label, 16, bold=bold))
            for c, (v, (_, right, fmt, width)) in enumerate(zip(values, columns)):
                if width:
                    body.append(bar(right - 80 - width, y + 15, v / peak[c] * width, 14, color))
                body.append(text(right, y + 28, fmt(v), 17, bold=bold, end=True))
            y += 44
    card(y + 14, body, out)


def methods(rows, out):
    body = [text(40, 40, "Yöntem", 15, MUTED), text(290, 40, "Ne demek?", 15, MUTED)]
    for i, (name, meaning) in enumerate(rows):
        y = 60 + 44 * i
        body += [f'<path d="M0 {y}h960" stroke="{LINE}"/>', bar(40, y + 15, 14, 14, COLOR.get(name, BASE)),
                 text(66, y + 28, name, 17, bold=True), text(290, y + 28, meaning)]
    card(74 + 44 * len(rows), body, out)


def render():
    data = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
    # Claude Code'un bu oturum için kendi kaydettiği tutar; fiyatlar değişirse burada patlar
    pro2 = next(r for r in data if r["test"] == "test2" and r["yontem"] == "Unobvious")
    assert abs(total(pro2) - 5.9576946) < 1e-6

    money, minutes, tokens, requests = (fmt for _, _, fmt in METRICS)
    sums = lambda stages: [sum(f(a) for a in stages) for _, f, _ in METRICS]
    detail = [("Maliyet", 590, money, 100), ("Süre", 690, minutes, 0), ("Çıktı token", 815, tokens, 0), ("API isteği", 920, requests, 0)]
    blue, orange = COLOR.values()
    summary = []
    en = LANG == "en"
    for test, name, title in (
            ("test1", "1. Kahve dükkânı", [f"Coffee shop: [{blue}|Unobvious] cost 2.7× as much", "and took 7.8× as long"] if en else
             [f"Kahve dükkânı: [{blue}|Unobvious]’un maliyeti", "2,7 katına, süresi 7,8 katına çıktı"]),
            ("test2", "2. Araç kiralama", [f"Car rental: [{orange}|Ponytail] cut Unobvious’s", "cost by 23% and time by 53%"] if en else
             [f"Araç kiralama: [{orange}|Ponytail], Unobvious’un", "maliyetini %23, süresini %53 düşürdü"])):
        runs = [r for r in data if r["test"] == test]
        chart(runs, title, f"{test}-maliyet.svg")
        groups, short = [], []
        for r in runs:
            color, stages = COLOR.get(r["yontem"], BASE), r["asamalar"]
            rows = [(a["ad"], color, False, sums([a])) for a in stages] if len(stages) > 1 else []
            groups.append((r["yontem"], rows + [("Toplam" if rows else stages[0]["ad"], color, True, sums(stages))]))
            if len(stages) > 2:  # eleştiri ve düzeltme turu alan oturum: özette ilk sürümü de göster
                short += [(r["yontem"] + (", first version" if en else ", ilk sürüm"), color, False, sums(stages[:1])[:2]),
                          (r["yontem"] + (", after fixes" if en else ", düzeltilmiş hâli"), color, False, sums(stages)[:2])]
            else:
                short.append((r["yontem"], color, False, sums(stages)[:2]))
        summary.append((name, short))
        table(("Yöntem", "Aşama"), detail, groups, f"{test}-tablo.svg")
        print(f"\n**{tr(name)}**\n\n| " + " | ".join(map(tr, ("Yöntem", "Aşama", "Maliyet", "Süre", "Çıktı token", "API isteği"))) + " |\n|---|---|--:|--:|--:|--:|")
        for method, rows in groups:
            for label, _, _, v in rows:
                print(f"| {tr(method)} | {tr(label)} | " + " | ".join(f(x) for f, x in zip((money, minutes, tokens, requests), v)) + " |")
    table(("Test", "Yöntem"), [("Maliyet", 690, money, 110), ("Süre", 920, minutes, 110)], summary, "ozet-tablo.svg")
    methods([("Sadece prompt", "Hiçbir skill kullanılmadı"),
             ("Prompt + Unslop", "Site skill’siz yapıldı, sonra Unslop ile AI izleri temizlendi"),
             ("Unobvious", "Site bu plugin ile yapıldı"),
             ("Unobvious + Ponytail", "Site bu plugin ile, Ponytail açıkken yapıldı")], "yontemler-tablo.svg")


if __name__ == "__main__":
    for LANG in ("tr", "en"):
        print(f"\n<!-- {LANG} -->")
        render()
