# Excel Report Automator

Upload any Excel (`.xlsx` / `.xls`) or CSV file and get a report an analyst would actually write:

- automatic data profiling
- **plain-English insights** (missing data, duplicates, outliers, correlations, trends, and more)
- charts
- a downloadable Excel workbook and PDF

No external AI API is required. Insights are generated from the data with deterministic rules.

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (usually http://localhost:8501), upload a spreadsheet, read the Key Insights section, and generate an Excel + PDF report when you want a file you can share.

If the data looks messy, clean it first with the [Data Cleaning Tool](https://compl-data-cleaning.streamlit.app/), then come back here to brief.

## Deploy (Streamlit Community Cloud + Gumroad)

The app opens behind a Gumroad license gate. Until a product id is set
in secrets, it shows "not on sale yet" and never calls Gumroad.

**Gumroad (once for both tools)**

1. Create a product for this app ($19) and turn on **Generate a unique license key per sale**.
2. Optional: create the "Complete Toolkit" bundle ($29) with license keys on. One key then unlocks both tools.
3. Copy each product's **Product ID** (product → Edit, under the license key option) and its public link (`https://YOUR-NAME.gumroad.com/l/report-automator`).

**Streamlit Community Cloud**

1. New app → this repository, branch `main`, main file `app.py`.
2. Advanced settings → Python **3.12** or **3.13** (the pinned versions were tested on 3.13).
3. Secrets → paste the keys from `.streamlit/secrets.toml.example` with your real values.
4. Deploy, then buy your own product with a 100% discount code and check that the key unlocks the app.
5. Optional: `GUMROAD_MAX_USES` caps how many times one key can unlock the app. Each new browser session counts as one unlock, so pick a generous number (for example 50). Leave it at 0 for no limit.
5. If the Data Cleaning Tool moves to a new URL, update `DATA_CLEANING_TOOL_URL` in `ui.py`.

**Tests**

```bash
pip install -r requirements-dev.txt
pytest
```
