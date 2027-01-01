"""Chelsea 2024/25: KPI, đối chiếu dữ liệu và biểu đồ. Chạy: python chelsea_analysis.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
XLSX = BASE / "chelsea2024-2025.xlsx"
OUT = BASE / "images"
OUT.mkdir(exist_ok=True)
BLUE, GREY = "#034694", "#9aa5b1"

fx = pd.read_excel(XLSX, "fixtures")
table = pd.read_excel(XLSX, "league table").set_index("team")
players = pd.read_excel(XLSX, "Stats")
epl = pd.read_excel(XLSX, "stats_epl")

# 1. Nhật ký 38 trận
m = fx[(fx.Home == "Chelsea") | (fx.Away == "Chelsea")].sort_values("Date").copy()
home = m.Home == "Chelsea"
m["venue"] = np.where(home, "Sân nhà", "Sân khách")
m["GF"] = np.where(home, m.HomeScore, m.AwayScore)
m["GA"] = np.where(home, m.AwayScore, m.HomeScore)
m["points"] = np.select([m.GF > m.GA, m.GF == m.GA], [3, 1], 0)

# 2. Đối chiếu với bảng xếp hạng
official = table.loc["Chelsea"]
checks = {"Số trận": (len(m), official["match played"]), "Điểm": (m.points.sum(), official["points"]),
          "Bàn thắng": (m.GF.sum(), official["GF"]), "Bàn thua": (m.GA.sum(), official["GA"])}
for name, (got, exp) in checks.items():
    print(f"{name}: {got} / {exp} -> {'OK' if got == exp else 'LỆCH'}")

split = m.groupby("venue").agg(tran=("points", "size"), diem=("points", "sum"), GF=("GF", "sum"), GA=("GA", "sum"))
print(split)
print("Thắng/Hòa/Thua:", (m.points == 3).sum(), (m.points == 1).sum(), (m.points == 0).sum())
print(f"xG {official['xG']} | xGA {official['xGA']}")

# 3. Cầu thủ Chelsea so với TRUNG BÌNH CẢ GIẢI (không tính thủ môn)
out = epl[~epl.Pos.astype(str).str.contains("GK")]
league_avg = (out.Gls.sum() + out.Ast.sum()) / out.Min.sum() * 90
p = players[(players.Min >= 900) & ~players.Pos.astype(str).str.contains("GK")].copy()
p["ga90"] = (p.Gls + p.Ast) / p.Min * 90
top = p.nlargest(8, "ga90")
print(f"TB giải (bàn + kiến tạo)/90: {league_avg:.2f}")
print(top[["Player", "Min", "Gls", "Ast", "ga90"]].round(2).to_string(index=False))

def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=150)
    plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(range(1, len(m) + 1), m.points.cumsum(), color=BLUE, lw=2.5, marker="o", ms=3)
ax.set(title="Điểm tích lũy qua 38 trận (theo thứ tự thi đấu)", xlabel="Trận", ylabel="Điểm")
ax.grid(alpha=.3)
save(fig, "points.png")

fig, ax = plt.subplots(figsize=(8, 4))
split[["diem", "GF", "GA"]].rename(columns={"diem": "Điểm", "GF": "Bàn thắng", "GA": "Bàn thua"}).T.plot.bar(ax=ax, color=[BLUE, GREY], rot=0)
ax.set_title("Sân nhà và sân khách")
for c in ax.containers:
    ax.bar_label(c)
ax.legend(title="")
save(fig, "home_away.png")

fig, ax = plt.subplots(figsize=(9, 4.5))
ax.barh(top.Player[::-1], top.ga90[::-1], color=BLUE)
ax.axvline(league_avg, color="red", ls="--", label=f"TB cầu thủ Ngoại hạng Anh: {league_avg:.2f}")
ax.set_title("Bàn thắng + kiến tạo mỗi 90 phút (từ 900 phút)")
ax.legend()
save(fig, "players.png")
print("Đã lưu biểu đồ vào", OUT)
