"""Plot historical and projected changes in sea level."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import linregress


def draw_plot():
    """Create the sea level scatter plot and two regression projections."""
    data = pd.read_csv("epa-sea-level.csv")

    years = data["Year"]
    sea_levels = data["CSIRO Adjusted Sea Level"]

    fig, ax = plt.subplots()
    ax.scatter(years, sea_levels, label="Observed sea level", color="steelblue")

    # Fit the full historical record and project the trend through 2050.
    full_slope, full_intercept, _, _, _ = linregress(years, sea_levels)
    full_years = np.arange(years.min(), 2051)
    ax.plot(
        full_years,
        full_intercept + full_slope * full_years,
        color="firebrick",
        label="Since 1880",
    )

    # Fit a second trend using observations from 2000 onward.
    recent_data = data[data["Year"] >= 2000]
    recent_slope, recent_intercept, _, _, _ = linregress(
        recent_data["Year"], recent_data["CSIRO Adjusted Sea Level"]
    )
    recent_years = np.arange(2000, 2051)
    ax.plot(
        recent_years,
        recent_intercept + recent_slope * recent_years,
        color="darkorange",
        label="Since 2000",
    )

    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_xticks(np.arange(1850, 2100, 25))
    ax.legend()
    fig.tight_layout()
    fig.savefig("sea_level_plot.png")
    return ax
