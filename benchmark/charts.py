"""data.json'daki token sayılarından maliyeti hesaplar, tabloyu yazar ve grafikleri çizer: python charts.py"""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
# Claude Opus 5.5 API liste fiyatı, 1 milyon token başına dolar
PRICE = {"girdi": 4, "cache_yazma_5dk": 5, "cache_yazma_1sa": 8, "cache_okuma": 0.2, "cikti": 20}
PARTS = [("Çıktı", "#257de0", ["cikti"]),
         ("Cache yazma", "#f47230", ["cache_yazma_5dk", "cache_yazma_1sa"]),
         ("Cache okuma ve girdi", "#00b894", ["cache_okuma", "girdi"])]
INK, MUTED = "#191919", "#666666"


def cost(tokens, keys=PRICE):
    return sum(tokens[k] * PRICE[k] for k in keys) / 1e6


def total(run):
    return sum(cost(a["token"]) for a in run["asamalar"])


def chart(runs, title, out):
    plt.rcParams["font.family"] = ["Segoe UI", "DejaVu Sans"]
    fig, ax = plt.subplots(figsize=(10, 1.5 + 0.75 * len(runs)), dpi=160)
    for y, run in enumerate(runs):
        left = 0
        for _, color, keys in PARTS:
            w = sum(cost(a["token"], keys) for a in run["asamalar"])
            ax.barh(y, w, 0.42, left, color=color, edgecolor="white", linewidth=1.5)
            if w > 0.3:
                ax.text(left + w / 2, y, f"${w:.2f}", ha="center", va="center", color=INK, fontsize=9)
            left += w
        ax.text(left + 0.06, y, f"${left:.2f}", va="center", color=INK, fontsize=12, fontweight="bold",
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 1})
    ax.set_yticks(range(len(runs)), [r["yontem"] for r in runs], fontsize=11, color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 7)  # iki grafik aynı ölçekte
    ax.xaxis.set_major_formatter("${x:.0f}")
    ax.tick_params(length=0, colors=MUTED)
    ax.tick_params(axis="y", colors=INK)
    ax.grid(axis="x", color="#e6e6e6", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    fig.suptitle(title, x=0.02, ha="left", fontsize=14, fontweight="bold", color=INK)
    fig.legend([plt.Rectangle((0, 0), 1, 1, color=c) for _, c, _ in PARTS], [n for n, _, _ in PARTS],
               loc="lower left", bbox_to_anchor=(0.01, 0), ncol=3, frameon=False, fontsize=9, labelcolor=MUTED)
    fig.subplots_adjust(left=0.23, right=0.97, top=0.86, bottom=0.2)
    fig.savefig(HERE / "img" / out)


if __name__ == "__main__":
    data = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
    # Claude Code'un bu oturum için kendi kaydettiği tutar; fiyatlar değişirse burada patlar
    pro2 = next(r for r in data if r["test"] == "test2" and r["yontem"] == "Unobvious")
    assert abs(total(pro2) - 5.9576946) < 1e-6

    for test, title in (("test1", "Test 1: Lale Kahve, oturum maliyeti"), ("test2", "Test 2: araç kiralama, oturum maliyeti")):
        runs = [r for r in data if r["test"] == test]
        chart(runs, title, f"{test}-maliyet.png")
        print(f"\n{test}\n| Yöntem | Aşama | Maliyet | Süre | API isteği | Çıktı token |\n|---|---|--:|--:|--:|--:|")
        for r in runs:
            rows = r["asamalar"] if len(r["asamalar"]) > 1 else []
            for a in rows:
                print(f"| {r['yontem']} | {a['ad']} | ${cost(a['token']):.2f} | {a['sure_sn'] / 60:.1f} dk | {a['istek']} | {a['token']['cikti']:,} |")
            s = lambda f: sum(f(a) for a in r["asamalar"])
            print(f"| **{r['yontem']}** | **Toplam** | **${total(r):.2f}** | **{s(lambda a: a['sure_sn']) / 60:.1f} dk** | **{s(lambda a: a['istek'])}** | **{s(lambda a: a['token']['cikti']):,}** |")
