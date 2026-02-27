# Workforce Experience Dashboard

This repository contains a small analytics pipeline and dashboard built from the IBM HR Employee Attrition sample dataset (year 1) with a simulated second year. The project cleans the data, simulates year‑2 changes, runs analyses, and produces outputs used by a static dashboard.

**Repository Structure**
- [dashboard.html](dashboard.html) — static dashboard built from analysis outputs 
- Click on this webpage to view the visualization dashboard (https://squire-readen.github.io/IBM-Employee-Analysis/dashboard.html)

- [requirements.txt](requirements.txt) — Python dependencies
- data/ — source and generated datasets
	- [data/year1_clean.csv](data/year1_clean.csv)
	- [data/year2_simulated.csv](data/year2_simulated.csv)
	- [data/combined_both_years.csv](data/combined_both_years.csv)
- notebooks/ — exploratory & cleaning notebooks
	- [notebooks/data cleaning.ipynb](notebooks/data%20cleaning.ipynb)
- outputs/ — final CSVs produced by analysis
	- [outputs/action_planning.csv](outputs/action_planning.csv)
	- [outputs/attrition_risk.csv](outputs/attrition_risk.csv)
	- (other summary CSVs)
- scripts/ — processing and analysis scripts
	- [scripts/step1_clean_data.py](scripts/step1_clean_data.py)
	- [scripts/step2_simulate_year2.py](scripts/step2_simulate_year2.py)
	- [scripts/step3_analysis.py](scripts/step3_analysis.py)

Getting started
-----------------
1. Create a virtual environment (recommended) and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1    # PowerShell
pip install -r requirements.txt
```

2. Run the processing pipeline in order:

- Clean year‑1 raw data:
	- `python scripts/step1_clean_data.py` (produces `data/year1_clean.csv`)
- Simulate year‑2 (creates `data/year2_simulated.csv` and combined file):
	- `python scripts/step2_simulate_year2.py`
- Run analysis and generate dashboard data (writes files to `outputs/`):
	- `python scripts/step3_analysis.py`

Notebooks
---------
Open [notebooks/data cleaning.ipynb](notebooks/data%20cleaning.ipynb) to see the interactive cleaning and transformation steps used to create `data/year1_clean.csv`.

Dashboard
---------
`dashboard.html` is a static dashboard which reads the CSV outputs produced by `step3_analysis.py`. Open it in a browser for a quick visual report.

Notes
-----
- Year‑1 data originates from the IBM HR sample dataset; year‑2 is simulated to support year‑over‑year comparisons.
- The `outputs/` folder contains the CSV files used by the dashboard and for action planning.

License
-------