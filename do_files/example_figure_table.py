"""
Example: FRED time-series figure and a simple OLS regression table.
Figure: US unemployment rate (UNRATE), 2000-present.
Table : OLS of the monthly change in the unemployment rate
        on the monthly change in the effective federal funds rate.

Data (FRED CSVs) are downloaded with curl beforehand:
  curl "https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE"   > data/UNRATE.csv
  curl "https://fred.stlouisfed.org/graph/fredgraph.csv?id=FEDFUNDS" > data/FEDFUNDS.csv
"""

import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

DARKGREEN = "#006400"

# NBER US business cycles (peak, trough) — monthly dates within the sample
NBER_RECESSIONS = [
    ("2001-03-01", "2001-11-01"),
    ("2007-12-01", "2009-06-01"),
    ("2020-02-01", "2020-04-01"),
]

# mathpazo (Palatino) fonts, matching the LaTeX document
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Palatino", "Palladio", "URW Palladio L", "P052", "TeX Gyre Pagella"],
    "mathtext.fontset": "custom",
    "mathtext.rm": "Palatino",
    "mathtext.it": "Palatino:italic",
    "mathtext.bf": "Palatino:bold",
})


def load_fred(series_id: str) -> pd.DataFrame:
    df = pd.read_csv(os.path.join("data", f"{series_id}.csv"))
    df["observation_date"] = pd.to_datetime(df["observation_date"])
    return df.set_index("observation_date")


# ---------------------------------------------------------------- figure
unrate = load_fred("UNRATE").loc["2000":]
unrate.columns = ["unrate"]

fig, ax = plt.subplots(figsize=(7.5, 3.6))
for peak, trough in NBER_RECESSIONS:
    ax.axvspan(pd.Timestamp(peak), pd.Timestamp(trough),
               color="gray", alpha=0.35, zorder=0)
ax.plot(unrate.index, unrate["unrate"], color=DARKGREEN, linewidth=1.4)
ax.set_xlabel("Year", fontsize=14)
ax.set_ylabel("Percent", fontsize=14)
ax.tick_params(axis="both", labelsize=12)
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", alpha=0.3)
fig.tight_layout()
fig.savefig("Figures/unrate.pdf")
plt.close(fig)

# ---------------------------------------------------------------- regression
fedfunds = load_fred("FEDFUNDS").loc["2000":]
fedfunds.columns = ["fedfunds"]

df = unrate.join(fedfunds, how="inner").dropna()
df["d_unrate"] = df["unrate"].diff()
df["d_fedfunds"] = df["fedfunds"].diff()
df = df.dropna(subset=["d_unrate", "d_fedfunds"])

y, x = df["d_unrate"], df["d_fedfunds"]
n = len(df)
X = pd.concat([pd.Series(1.0, index=df.index, name="const"), x], axis=1)
beta, *_ = np.linalg.lstsq(X.values, y.values, rcond=None)
resid = y.values - X.values @ beta
df_resid = n - X.shape[1]
sigma2 = resid @ resid / df_resid
vcov = sigma2 * np.linalg.inv(X.T.values @ X.values)
se = np.sqrt(np.diag(vcov))
tstat = beta / se
pval = 2 * (1 - stats.t.cdf(np.abs(tstat), df_resid))
r2 = 1 - resid @ resid / ((y.values - y.mean()) ** 2).sum()


def stars(p):
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.1 else ""


def fmt(c, s, p):
    line1 = f"{c:6.3f}{stars(p)}"
    line2 = f"({s:.3f})"
    return f"{line1} \\\\ \n    & {line2}"


table = rf"""\begin{{table}}[h!]
    \centering
    \caption{{Unemployment and monetary policy: monthly changes}}
    \label{{tab:example regression}}
    \renewcommand{{\arraystretch}}{{1.1}}
    \begin{{tabular}}{{lc}}
    \hline
    \hline
     & $\Delta$ UR \\
    \hline
    $\Delta$ FFR & {fmt(beta[1], se[1], pval[1])} \\
    Constant                    & {fmt(beta[0], se[0], pval[0])} \\
    \hline
    Observations & {n} \\
    $R^2$        & {r2:.3f} \\
    \hline
    \hline
    \end{{tabular}}
    \begin{{flushleft}}
    \footnotesize{{\emph{{Notes}}: Monthly data, {df.index[0]:%Y}--{df.index[-1]:%Y}, from FRED.
    $\Delta$ UR and $\Delta$ FFR denote monthly changes in the unemployment rate and the effective
    federal funds rate, respectively. Standard errors in parentheses. *** $p<0.01$, ** $p<0.05$, * $p<0.1$.}}
    \end{{flushleft}}
\end{{table}}
"""

with open("Tables/example_regression.tex", "w") as f:
    f.write(table)

print(f"n = {n}, R2 = {r2:.3f}")
print(f"coef d_fedfunds = {beta[1]:.4f} (se {se[1]:.4f}, p {pval[1]:.3f})")
print(f"coef const      = {beta[0]:.4f} (se {se[0]:.4f}, p {pval[0]:.3f})")
