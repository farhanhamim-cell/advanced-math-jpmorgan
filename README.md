# JPMorgan Chase: Annual Revenue vs. Stock Return

- **Website URL:** https://farhanhamim-cell.github.io/advanced-math-jpmorgan/
- **Research Question:** How does JPMorgan Chase's (`JPM`) annual stock return change when its annual revenue is higher?
- **Data Source:** `data/jpm_annual.csv` (annual revenue in $ billions and annual stock return % for 2018–2025).
- **Analyses (`src/analyze.py`):**
  1. **Summary Statistics & Pearson Correlation:** Computes average annual revenue ($138.76B), average annual stock return (14.69%), and Pearson correlation ($r = 0.408$).
  2. **Simple Linear Regression (Line of Best Fit):** Fits `return = 0.328 * revenue - 30.84` using ordinary least squares (`np.polyfit`).
- **Main Findings:** While JPMorgan's annual revenue grew across the period and shows a moderate positive correlation ($r = 0.408$) with stock returns, yearly stock returns still fluctuate sharply (including negative years like 2018, 2020, and 2022), showing that higher revenue alone does not guarantee a positive annual stock return.
- **Repository Structure:**
  - `README.md` — Project overview, findings, and website link
  - `data/jpm_annual.csv` — Dataset
  - `src/analyze.py` — Python analysis and PDF figure generation script
  - `figures/return_vs_revenue.pdf` — Scatter plot with fitted trend line
  - `figures/annual_returns.pdf` — Bar chart of annual stock returns by year
  - `index.html` — Website source file
