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
