"""Charts for the freeCodeCamp forum page view time series."""

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters

register_matplotlib_converters()

DATA_FILE = "fcc-forum-pageviews.csv"
MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]
MONTH_ABBREVIATIONS = [month[:3] for month in MONTHS]

# Read the supplied dataset and remove the lowest and highest 2.5% of days.
df = pd.read_csv(DATA_FILE, index_col="date", parse_dates=True)
df = df[
    (df["value"] >= df["value"].quantile(0.025))
    & (df["value"] <= df["value"].quantile(0.975))
]


def draw_line_plot():
    """Return and save the daily page views line chart."""
    fig, ax = plt.subplots(figsize=(16, 6))
    ax.plot(df.index, df["value"], color="steelblue")
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")
    fig.tight_layout()
    fig.savefig("line_plot.png")
    return fig


def draw_bar_plot():
    """Return and save average page views by year and calendar month."""
    df_bar = df.copy().reset_index()
    df_bar["year"] = df_bar["date"].dt.year
    df_bar["month"] = df_bar["date"].dt.month_name()
    fig, ax = plt.subplots(figsize=(10, 8))
    monthly_averages = df_bar.pivot_table(
        index="year", columns="month", values="value", aggfunc="mean"
    ).reindex(columns=MONTHS, fill_value=0)
    years = monthly_averages.index.tolist()
    bar_width = 0.8 / len(MONTHS)
    for month_number, month in enumerate(MONTHS):
        positions = [
            year_number - 0.4 + (month_number + 0.5) * bar_width
            for year_number in range(len(years))
        ]
        ax.bar(
            positions,
            monthly_averages[month].fillna(0).values,
            width=bar_width,
            color=sns.color_palette("husl", len(MONTHS))[month_number],
        )
    ax.set_xticks(range(len(years)), [str(year) for year in years])
    ax.set_xlabel("Years")
    ax.set_ylabel("Average Page Views")
    ax.legend(
        handles=[
            Patch(color=sns.color_palette("husl", len(MONTHS))[index], label=month)
            for index, month in enumerate(MONTHS)
        ],
        title="Months",
    )
    fig.tight_layout()
    fig.savefig("bar_plot.png")
    return fig


def draw_box_plot():
    """Return and save adjacent yearly trend and monthly seasonality boxes."""
    df_box = df.copy().reset_index()
    df_box["year"] = df_box["date"].dt.year.astype(str)
    df_box["month"] = pd.Categorical(
        df_box["date"].dt.strftime("%b"),
        categories=MONTH_ABBREVIATIONS,
        ordered=True,
    )

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))
    sns.boxplot(data=df_box, x="year", y="value", ax=ax1)
    sns.boxplot(
        data=df_box, x="month", y="value", order=MONTH_ABBREVIATIONS, ax=ax2
    )
    ax1.set_title("Year-wise Box Plot (Trend)")
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Page Views")
    ax2.set_title("Month-wise Box Plot (Seasonality)")
    ax2.set_xlabel("Month")
    ax2.set_ylabel("Page Views")
    fig.tight_layout()
    fig.savefig("box_plot.png")
    return fig
