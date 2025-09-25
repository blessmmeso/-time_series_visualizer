import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 1. Import data
df = pd.read_csv("fcc-forum-pageviews.csv", parse_dates=['date'], index_col='date')

# 2. Clean data by removing top 2.5% and bottom 2.5% of page views
lower = df['value'].quantile(0.025)
upper = df['value'].quantile(0.975)
df = df[(df['value'] >= lower) & (df['value'] <= upper)]


# 3. Draw Line Plot
def draw_line_plot():
    # Make a copy
    data = df.copy()

    fig, ax = plt.subplots(figsize=(12,6))
    ax.plot(data.index, data['value'], color='red', linewidth=1)

    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    fig.savefig("line_plot.png")
    return fig


# 4. Draw Bar Plot
def draw_bar_plot():
    # Make a copy and add year/month columns
    data = df.copy()
    data['year'] = data.index.year
    data['month'] = data.index.month

    # Pivot table to get average views per month for each year
    df_bar = data.groupby(['year', 'month'])['value'].mean().unstack()

    # Plot bar chart
    fig = df_bar.plot(kind='bar', figsize=(12,8)).figure
    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title='Months', labels=[
        'Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'
    ])
    plt.tight_layout()

    fig.savefig("bar_plot.png")
    return fig


# 5. Draw Box Plots
def draw_box_plot():
    # Make a copy and add year/month columns
    data = df.copy()
    data.reset_index(inplace=True)
    data['year'] = data['date'].dt.year
    data['month'] = data['date'].dt.strftime('%b')
    data['month_num'] = data['date'].dt.month

    # Sort by month number for correct order
data = data.sort_values('month_num')

    fig, axes = plt.subplots(1, 2, figsize=(16,6))

    # Year-wise box plot (Trend)
sns.boxplot(x='year', y='value', data=data, ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Month-wise box plot (Seasonality)
sns.boxplot(x='month', y='value', data=data, ax=axes[1])
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    fig.savefig("box_plot.png")
    return fig


if __name__ == "__main__":
    line_fig = draw_line_plot()
    bar_fig = draw_bar_plot()
    box_fig = draw_box_plot()
    print("Plots saved as line_plot.png, bar_plot.png, box_plot.png")
