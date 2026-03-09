# Production Trend Analytics for Forecasting

![Oil rate vs time for multiple wells](images/cell_044_output_00_plotly.png)

Applied production analytics workflow for upstream operations teams, built from daily well-level oil, gas, and water history.  
The notebook combines engineering diagnostics and data-science methods to move from raw production data to forecasting-ready signals and portfolio-level decision metrics.

## Why This Project Matters

Forecast quality in production operations depends on two things: data discipline and physically meaningful interpretation.  
This project shows both, by linking phase-rate behavior, depletion progression, smoothing, and trend fitting to practical engineering questions such as intervention timing, decline behavior, and delivery planning.

## What the Notebook Delivers

1. **Data standardization and temporal alignment** for multi-well surveillance.
2. **Single-well diagnostics** to inspect oil decline behavior before adding complexity.
3. **Oil-gas-water phase coupling views** to reveal interaction effects and potential water encroachment signals.
4. **Multi-well comparative analytics** using static and interactive visuals.
5. **Cumulative production tracking** to quantify long-term recovery progression.
6. **Rolling mean conditioning** for short-horizon forecast stability.
7. **Polynomial trend fitting** to express decline shape in compact analytic form.
8. **Portfolio indicators** linking active well count to annual output.

## Technical Depth Highlights

- Converts long-format production records into a **wide, date-indexed well matrix** for downstream forecasting operations.
- Uses both **rate-space** and **cumulative-space** representations to separate short-term volatility from structural behavior.
- Integrates **interactive Plotly controls** (range sliders and dropdowns) to support surveillance review and engineering handoffs.
- Builds a traceable chain from **well-level behavior** to **field-level planning metrics**.
- Preserves output artifacts for reporting and stakeholder communication.

## Repository Structure

```text
Notebook1/
├── Notebook1.ipynb
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md
│   └── .gitkeep
├── docs/
│   └── figures/
│       ├── oil_rate_interactive_timeseries.png
│       └── active_wells_vs_total_production.png
├── images/
│   └── cell_*_output_*_{matplotlib|plotly}.png
└── scripts/
    └── extract_notebook_images.py
```

## Dataset Contract

Place the source file in `data/Buchan_Daily_Production_Data.csv` (recommended), or set an environment variable `BUCHAN_DATA_PATH`.

Expected core columns:

| Source Column | Standardized Name | Meaning |
|---|---|---|
| `DATE_` | `Date` | Measurement timestamp |
| `DAILY_WELL_DRY_OIL_BBL` | `OilRate` | Oil rate (bbl/day) |
| `PRODUCED_GAS_GAS_MMCF` | `GasRate` | Gas rate |
| `PRODUCED_WATER_BBL` | `WaterRate` | Water rate (bbl/day) |
| `WELLID` | `WELLID` | Unique well identifier |

## Quick Start

1. **Clone the repository**
   ```bash
   git clone <your-public-repo-url>
   cd <repo-folder>
   ```
2. **Create and activate an environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows PowerShell
   # source .venv/bin/activate  # macOS/Linux
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Add the dataset**
   - Preferred: copy CSV to `data/Buchan_Daily_Production_Data.csv`
   - Alternative: set `BUCHAN_DATA_PATH` to the CSV location
5. **Run the notebook**
   ```bash
   jupyter lab Notebook1.ipynb
   ```

## Reproducible Figure Export

Export all notebook visual outputs (Matplotlib and Plotly) to PNG:

```bash
python scripts/extract_notebook_images.py Notebook1.ipynb --output images
```

## Example Outputs

**Polynomial curve fitting of oil-rate trend**

![Polynomial curve fitting of oil-rate trend](images/cell_041_output_00_plotly.png)

**Cumulative Production Rates**

![cumulative production rates](images/cell_034_output_00_plotly.png)

## Production Engineering Use Cases

- Decline surveillance and intervention candidate screening.
- Rate smoothing for operational forecast updates.
- Cross-well comparison for optimization prioritization.
- Annual planning checks to separate uptime effects from productivity effects.

## License

This project is released under the **MIT License**. See [LICENSE](LICENSE).

## Credits

**Author:** Destiny Otto
