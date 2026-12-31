# Supply Chain & Inventory Optimization — Streamlit companion

This is a separate web implementation of the native Power BI report. It uses the same SQL-processed dataset and reproduces all 21 model calculations in Python; it does not render or modify the PBIX. Data is a 100-SKU snapshot, not a live SQL connection.

## Upload and deploy

1. Extract the ZIP on your computer.
2. Open your existing repository: https://github.com/Ritik07gupta/Supply-Chain-Inventory-Optimization
3. At the repository root choose Add file > Upload files. Drag in the extracted files and the .streamlit folder (preserve .streamlit/config.toml). Commit the changes. Do not delete your SQL scripts, PBIX or README. If the identical supply_chain_final.csv is already at the root, there is no need to upload it again.
4. Open https://share.streamlit.io and sign in with your existing account.
5. Create app > Deploy a public app from GitHub (or “Yup, I have an app”).
6. Repository: Ritik07gupta/Supply-Chain-Inventory-Optimization. Branch: main (or actual default branch). Main file path: app.py. Suggested subdomain: ritik-supply-chain (if available). In Advanced settings select Python 3.12 if available.
7. Deploy. Wait for the build and report any red error logs. Test three pages, select a category and use Clear all filters. Confirm the app is publicly viewable in an incognito window before putting its live URL on your resume.

Only deploy the dataset if it is authorized for public use. No secrets are required.

## Run locally (optional)
From the extracted folder in a terminal:
```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m streamlit run app.py
```

## Validation
Tested with Python 3.12, Streamlit 1.69, pandas 2.2.3, Plotly 6.9. All three page scripts and charts executed with Streamlit AppTest. Filter, reset and review-only action list tests passed; 16 dashboard KPI values matched the Power BI baseline. Actual cloud deployment and visual review in a browser are still pending.

Business limits: source currency and time units are unspecified; data has no timestamps. Review flags are stock thresholds, not predicted stockout probabilities. Inspection pass share includes pending records. Retail stock value is not acquisition cost.
