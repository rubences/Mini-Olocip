import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

os.makedirs("artifacts", exist_ok=True)

y = pd.read_csv("data/sales_weekly.csv")
# Media móvil 4
y["forecast_ma"] = y["demand"].rolling(window=4).mean()

# Suavizado exponencial simple
alpha = 0.4
level = y["demand"].iloc[0]
ets = []
for i in range(len(y)):
    level = alpha*y["demand"].iloc[i] + (1-alpha)*level
    ets.append(level)
y["forecast_ets"] = ets

def mape(y_true, y_pred):
    yt = np.array(y_true, dtype=float)
    yp = np.array(y_pred, dtype=float)
    mask = (yt != 0) & ~np.isnan(yp)
    return np.mean(np.abs((yt[mask]-yp[mask]) / yt[mask]))*100

mae_ma = (y["demand"] - y["forecast_ma"]).abs().mean()
mae_ets = (y["demand"] - y["forecast_ets"]).abs().mean()
mape_ma = mape(y["demand"], y["forecast_ma"])
mape_ets = mape(y["demand"], y["forecast_ets"])

better = "ETS" if mape_ets < mape_ma else "MA(4)"

with open("artifacts/forecast_report.txt", "w", encoding="utf-8") as f:
    f.write(f"MAE/MAPE → MA(4): {mae_ma:.2f}/{mape_ma:.1f}% | ETS: {mae_ets:.2f}/{mape_ets:.1f}%\n")
    if better == "ETS":
        f.write("Recomendación: usar ETS para las próximas 2 semanas. Aumentar inventario un 2–4%.\n")
    else:
        f.write("Recomendación: usar MA(4) para las próximas 2 semanas. Mantener inventario y revisar semanalmente.\n")

# Gráfico
plt.figure()
plt.plot(y["week"], y["demand"], label="Demanda real")
plt.plot(y["week"], y["forecast_ma"], label="MA(4)")
plt.plot(y["week"], y["forecast_ets"], label="ETS(0.4)")
plt.legend()
plt.xlabel("Semana"); plt.ylabel("Demanda")
plt.title("Demanda vs Pronósticos")
plt.tight_layout()
plt.savefig("artifacts/forecast_plot.png", dpi=150)