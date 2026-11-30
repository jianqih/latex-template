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

from lattab import regression_table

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

import statsmodels.formula.api as smf

model = smf.ols("d_unrate ~ d_fedfunds", data=df).fit()

table = regression_table(
    [model],
    model_names=[r"$\Delta$ UR"],
    caption="Unemployment and monetary policy: monthly changes",
    label="tab:example regression",
    style="hline-hline",
    rename={"d_fedfunds": r"$\Delta$ FFR", "Intercept": "Constant"},
    notes=(
        f"Monthly data, {df.index[0]:%Y}--{df.index[-1]:%Y}, from FRED. "
        r"$\Delta$ UR and $\Delta$ FFR denote monthly changes in the "
        "unemployment rate and the effective federal funds rate, "
        "respectively. Standard errors in parentheses. "
        "*** $p<0.01$, ** $p<0.05$, * $p<0.1$."
    ),
)

with open("Tables/example_regression.tex", "w") as f:
    f.write(table)

print(f"n = {int(model.nobs)}, R2 = {model.rsquared:.3f}")
print(model.summary().tables[1])
