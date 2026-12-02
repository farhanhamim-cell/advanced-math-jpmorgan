# advanced-math-jpmorgan
Project Advanced Math: Analysis of JPMorgan Chase annual revenue and stock returns in Python, with PDF visualizations and an HTML report
1.Question: How does JPMorgan Chase's (JPM) annual stock return change when its annual revenue is higher?
2.Simple Dataset :
year,revenue_billions,stock_return_pct
2018, 109.0, -8.7
2019, 115.6, 42.9
2020, 119.5, -8.8
2021,121.6,24.6
2022,128.7,-15.3
2023,158.1,26.9
2024,177.6,40.9
2025,180.0,15.0
3.Python Script:
This does two easy analyses and makes two PDF charts:

Summary & Correlation: Prints average revenue, average return, and the correlation between revenue and stock return.

Simple Linear Trend (Line of Best Fit): Fits a straight line (y = a * x + b) predicting stock_return_pct from revenue_billions.

Python
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
df = pd.read_csv(BASE_DIR / "data" / "jpm_annual.csv")
fig_dir = BASE_DIR / "figures"
fig_dir.mkdir(parents=True, exist_ok=True)

# Analysis 1: Averages and correlation
corr = df["revenue_billions"].corr(df["stock_return_pct"])
print(f"Average revenue ($B): {df['revenue_billions'].mean():.2f}")
print(f"Average stock return (%): {df['stock_return_pct'].mean():.2f}")
print(f"Correlation (r): {corr:.3f}")

# Analysis 2: Simple linear regression (slope and intercept)
slope, intercept = np.polyfit(df["revenue_billions"], df["stock_return_pct"], 1)
print(f"Best-fit line: return = {slope:.3f} * revenue + {intercept:.2f}")

# Figure 1 (PDF): Scatter plot + best-fit line
plt.figure(figsize=(6, 4))
plt.scatter(df["revenue_billions"], df["stock_return_pct"], color="navy")
x_vals = np.linspace(df["revenue_billions"].min(), df["revenue_billions"].max(), 50)
plt.plot(x_vals, slope * x_vals + intercept, color="crimson", label="Trend line")
plt.title("JPM Stock Return vs. Annual Revenue")
plt.xlabel("Revenue ($ Billions)")
plt.ylabel("Annual Stock Return (%)")
plt.legend()
plt.tight_layout()
plt.savefig(fig_dir / "return_vs_revenue.pdf")
plt.close()

# Figure 2 (PDF): Bar chart of stock return by year
plt.figure(figsize=(6.5, 4))
colors = ["green" if r >= 0 else "red" for r in df["stock_return_pct"]]
plt.bar(df["year"].astype(str), df["stock_return_pct"], color=colors)
plt.axhline(0, color="black", linewidth=0.8)
plt.title("JPM Annual Stock Return by Year")
plt.xlabel("Year")
plt.ylabel("Stock Return (%)")
plt.tight_layout()
plt.savefig(fig_dir / "annual_returns.pdf")
plt.close()
4.Explanation:
Correlation (r): Measures whether revenue and stock returns move together (between -1 and +1). Even if revenue grows steadily over time, stock returns bounce up and down each year based on market mood, interest rates, and expectations—not just revenue.

Trend line (slope and intercept): Shows the average change in return per extra $1B of revenue on this small table, with the plain takeaway that higher revenue does not guarantee a positive stock return in a given year.
4.HTML Page:
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>JPMorgan Revenue vs. Stock Return</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 750px; margin: 40px auto; padding: 0 16px; line-height: 1.5; }
  </style>
</head>
<body>
  <h1>JPMorgan Chase: Revenue vs. Stock Return</h1>
  <p><strong>Question:</strong> How does JPMorgan's annual stock return relate to its annual revenue?</p>
  <h2>Analyses</h2>
  <p>We calculate summary averages, correlation, and a simple linear trend line using Python on annual revenue and stock return data.</p>
  <h2>Conclusion</h2>
  <p>JPMorgan's revenue grows steadily in many years, while annual stock returns fluctuate sharply—showing that revenue alone doesn't determine yearly stock performance.</p>
</body>
</html>
