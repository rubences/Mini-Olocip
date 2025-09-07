import os
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

os.makedirs("artifacts", exist_ok=True)

players = pd.read_csv("data/players.csv")
context = pd.read_csv("data/context.csv").iloc[0]

metrics = ["xg", "xa", "goals90", "inter90", "turnovers90"]
scaler = MinMaxScaler()
players[[f"n_{m}" for m in metrics]] = scaler.fit_transform(players[metrics])

# Pesos contextuales
w_xg = 0.30*context["club_style_possession"] + 0.40*(1 - context["club_style_possession"])
w = {
    "n_xg": w_xg,
    "n_xa": 0.20,
    "n_goals90": 0.25,
    "n_inter90": 0.15*context["press_intensity"],
    "n_turnovers90": -0.10
}

players["CPI"] = (
    w["n_xg"]*players["n_xg"] +
    w["n_xa"]*players["n_xa"] +
    w["n_goals90"]*players["n_goals90"] +
    w["n_inter90"]*players["n_inter90"] +
    w["n_turnovers90"]*players["n_turnovers90"]
) * 100

# Ranking y selección con presupuesto
BUDGET = 20_000_000
candidates = players.sort_values("CPI", ascending=False).reset_index(drop=True)

picked, spent = [], 0
for _, r in candidates.iterrows():
    if spent + r["market_value"] <= BUDGET and len(picked) < 2:
        picked.append(r)
        spent += r["market_value"]

# Guardar resultados
top10 = candidates[["name","pos","CPI","market_value"]].head(10)
top10.to_csv("artifacts/top10_cpi.csv", index=False)

picked_df = pd.DataFrame(picked)
picked_df.to_csv("artifacts/picked.csv", index=False)

# Informe simple en texto
with open("artifacts/scout_report.txt", "w", encoding="utf-8") as f:
    f.write("TOP 10 por CPI\n")
    f.write(top10.to_string(index=False))
    f.write("\n\nSelección (presupuesto 20M):\n")
    for _, p in picked_df.iterrows():
        f.write(f"- {p['name']} ({p['pos']}), MV €{int(p['market_value'])}, CPI {p['CPI']:.1f}\n")
    f.write(f"\nTotal gastado: €{int(spent)}\n")

print(top10)
print("\nSelección bajo presupuesto:")
print(picked_df[["name","pos","market_value","CPI"]])

# Gráfico
import matplotlib.pyplot as plt
plt.figure()
plt.bar(top10["name"], top10["CPI"])
plt.xticks(rotation=45, ha="right")
plt.title("CPI Top 10")
plt.tight_layout()
plt.savefig("artifacts/cpi_top10.png", dpi=150)