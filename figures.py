# -*- coding: utf-8 -*-
"""Ілюстрації класичних бібліометричних закономірностей (теоретичні моделі)."""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
plt.style.use(ROOT / "bibliometric.mplstyle")
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)

def sketch(artist):
    """Ледь нерівна лінія лише для декоративних елементів."""
    artist.set_sketch_params(scale=0.45, length=120, randomness=2)

def note(ax, label, xy, xytext):
    annotation = ax.annotate(
        label, xy, xytext=xytext, fontsize=10,
        arrowprops=dict(arrowstyle="->", lw=.9, color="black",
                        connectionstyle="arc3,rad=.12"))
    sketch(annotation.arrow_patch)

def save(fig, ax, filename):
    for spine in ax.spines.values():
        if spine.get_visible():
            sketch(spine)
    fig.tight_layout(pad=1.3)
    for ext in ("svg", "png"):
        fig.savefig(OUT / f"{filename}.{ext}")
    plt.show()
    plt.close(fig)

# Лотка: умовні відносні частоти за моделлю 1/n².
fig, ax = plt.subplots()
n = np.arange(1, 11)
ax.bar(n, 100 / n**2, width=.65, color="black")
ax.set(xlabel="Кількість публікацій на автора",
       ylabel="Відносна кількість авторів", xticks=n, ylim=(0, 112))
note(ax, "Багато авторів\nоднієї публікації", (1.35, 92), (3, 89))
note(ax, "Дедалі менше авторів", (7, 2.1), (5, 37))
save(fig, ax, "01_lotka")

# Бредфорд: три умовні зони, кожна з однаковим обсягом тематичних статей.
fig, ax = plt.subplots()
for y, count in zip([2, 1, 0], [2, 6, 18]):
    for i in range(count):
        ax.barh(y, 1/count, left=i/count, height=.55,
                color="white", edgecolor="black", linewidth=.9)
    label = "журнали" if count == 2 else "журналів"
    ax.text(1.04, y, f"{count} {label}", va="center", fontsize=10)
ax.set(yticks=[2,1,0], yticklabels=["Ядро","Зона 2","Зона 3"],
       xlim=(0,1.34), ylim=(-.65,2.65), xticks=[])
ax.set_xlabel("Однакова кількість тематичних статей")
for spine in ax.spines.values():
    spine.set_visible(False)
ax.tick_params(axis="y", length=0)
save(fig, ax, "02_bradford")

# Ципф: умовне співвідношення частота = 100 / ранг.
fig, ax = plt.subplots()
rank = np.arange(1, 31)
ax.plot(rank, 100/rank, color="black", marker="o", markersize=2.8)
ax.set(xlabel="Ранг слова за частотою",
       ylabel="Відносна частота", ylim=(0,112), xlim=(0,31))
note(ax, "Найуживаніші слова", (2,50), (7,82))
note(ax, "Багато рідкісних слів", (23,100/23), (14,33))
save(fig, ax, "03_zipf")

# Прайс: ідеалізоване експоненційне зростання за періодами подвоєння.
fig, ax = plt.subplots()
t = np.linspace(0,4,200)
ax.plot(t, 2**t, color="black")
k = np.arange(5)
ax.scatter(k, 2**k, color="black", s=19, zorder=3)
for x, y in zip(k,2**k):
    ax.annotate(f"{y}×", (x,y), xytext=(-5,9),
                textcoords="offset points", ha="right")
ax.set(xlabel="Час (періоди подвоєння)",
       ylabel="Відносний обсяг літератури", xticks=k,
       ylim=(0,18), xlim=(-.15,4.3))
note(ax, "За рівні проміжки часу\nобсяг подвоюється", (3.25,2**3.25), (.3,12))
save(fig, ax, "04_price")

# Лоренц і Джині: умовні 100 публікацій, не емпіричні дані.
citations = np.repeat([0, 1, 3, 16], 25)
citations = np.sort(citations)
p = np.arange(len(citations) + 1) / len(citations)
L = np.r_[0, np.cumsum(citations)] / citations.sum()
gini = 1 - np.sum(np.diff(p) * (L[1:] + L[:-1]))

fig, ax = plt.subplots(figsize=(6.3, 4.6))
ax.fill_between(p*100, L*100, p*100, facecolor="white",
                edgecolor="0.65", hatch="///", linewidth=0)
ax.plot(p*100, p*100, "--", color="black", lw=1.2)
ax.plot(p*100, L*100, color="black", lw=2)
for share in [50, 75]:
    value = np.interp(share/100, p, L)*100
    ax.plot([share, share, 0], [0, value, value],
            color="0.4", linestyle=":", lw=1)
    ax.scatter(share, value, color="black", s=20, zorder=4)
    ax.annotate(f"{share}% → {value:.0f}%", (share, value),
                xytext=(7, -12), textcoords="offset points", fontsize=10)
ax.text(8, 54, "Лінія цілковитої\nрівності", fontsize=10)
note(ax, "Крива Лоренца", (85, np.interp(.85,p,L)*100), (48, 78))
ax.text(48, 32, f"Джині = {gini:.3f}".replace(".", ","), fontsize=10,
        bbox=dict(facecolor="white", edgecolor="none", pad=2))
ax.set(xlabel="Накопичена частка публікацій, %",
       ylabel="Накопичена частка цитувань, %",
       xlim=(0,100), ylim=(0,100),
       xticks=[0,25,50,75,100], yticks=[0,5,20,50,75,100])
ax.set_aspect("equal", adjustable="box")
save(fig, ax, "05_lorenz_gini")
