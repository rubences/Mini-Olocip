# Guía No-Code (Excel/Sheets)

## Hojas
- `players`: name,pos,age,xg,xa,goals90,inter90,turnovers90,market_value  
- `context`: club_style_possession (0–1), press_intensity (0–1), youth_bias (0–1)  
- `sales_weekly`: week,demand

## Normalización min-max (ejemplo para xg)
`=(xg - MIN($xg$2:$xg$N)) / (MAX($xg$2:$xg$N) - MIN($xg$2:$xg$N))`

Repetir para `xa, goals90, inter90, turnovers90` (esta última irá con peso **negativo**).

## Pesos (celdas de parámetros)
- `w_xg = 0,30*club_style_possession + 0,40*(1 - club_style_possession)`
- `w_xa = 0,20`
- `w_goals90 = 0,25`
- `w_inter90 = 0,15*press_intensity`
- `w_turnovers90 = -0,10`

## CPI (0–100) por fila
`=100*(w_xg*n_xg + w_xa*n_xa + w_goals90*n_goals90 + w_inter90*n_inter90 + w_turnovers90*n_turnovers90)`

## Selección con presupuesto
Ordenar por `CPI` y elegir 2 jugadores sin superar el tope (ej. €20M) usando suma acumulada y `FILTER/IF`.

## Forecast
- **MA(4):** `=AVERAGE(demand[t-3]:demand[t])`
- **ETS(α):** nivel `L_t = α*demand_t + (1-α)*L_{t-1}` con α (p. ej., 0,4)
- **MAE:** `=AVERAGE(ABS(demand - forecast))`
- **MAPE (evitar ceros):** `=AVERAGE(IF(demand>0, ABS((demand-forecast)/demand), ))` (matricial)
- Elegir el modelo con menor MAPE y **traducir a acción** (inventario/turnos).