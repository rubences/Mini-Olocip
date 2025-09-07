# Mini-Olocip · Tema 1 (No-Code / Code-Optional)

Actividad aplicada basada en Olocip (IA en deporte/negocio) para el Tema 1 de Organización y Gestión de Empresas en Ingeniería Informática.

## Itinerarios
- **No-Code (recomendado):** usar Excel/Google Sheets con las fórmulas de `docs/sheets_no_code.md`.
- **Code-Optional (opcional):** usar `src/mini_scout.py` y `src/mini_forecast.py`.

## Estructura
- `data/`: CSV sintéticos (`players.csv`, `context.csv`, `sales_weekly.csv`)
- `src/`: scripts Python para CPI (scout) y forecast
- `docs/`: plantillas del dossier, one-pager, rúbrica y guía No-Code
- `tests/`: pruebas rápidas
- CI: `.github/workflows/ci.yml` (pytest + generación de artefactos)

## Cómo usar (rápido)
```bash
make setup
make run
make test