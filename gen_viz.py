import plotly.express as px
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", context="talk")
plt.rcParams['figure.dpi'] = 150
plt.rcParams['savefig.bbox'] = 'tight'

df = px.data.gapminder()
df.to_csv("gapminder.csv", index=False)

continent_colors = {
    "Africa": "#e07a5f", "Americas": "#3d5a80", "Asia": "#81b29a",
    "Europe": "#f2cc8f", "Oceania": "#6d597a"
}

# 1. Line chart: average life expectancy over time by continent
fig, ax = plt.subplots(figsize=(10, 6))
avg_life = df.groupby(["continent", "year"])["lifeExp"].mean().reset_index()
for cont, grp in avg_life.groupby("continent"):
    ax.plot(grp["year"], grp["lifeExp"], marker="o", label=cont,
            color=continent_colors[cont], linewidth=2.5)
ax.set_title("Rising Life Expectancy Across Continents, 1952-2007", fontsize=16, weight="bold")
ax.set_xlabel("Year")
ax.set_ylabel("Average Life Expectancy (years)")
ax.legend(title="Continent", loc="lower right", fontsize=10)
plt.tight_layout()
plt.savefig("01_life_expectancy_trend.png")
plt.close()

# 2. Bubble chart: GDP per capita vs life expectancy, 2007 snapshot
fig, ax = plt.subplots(figsize=(10, 7))
snap = df[df.year == 2007]
for cont, grp in snap.groupby("continent"):
    ax.scatter(grp["gdpPercap"], grp["lifeExp"], s=grp["pop"]/2e5,
               alpha=0.6, color=continent_colors[cont], label=cont, edgecolor="white", linewidth=0.5)
ax.set_xscale("log")
ax.set_title("Wealth vs. Health: GDP per Capita and Life Expectancy (2007)", fontsize=15, weight="bold")
ax.set_xlabel("GDP per Capita (log scale, USD)")
ax.set_ylabel("Life Expectancy (years)")
leg = ax.legend(title="Continent", loc="lower right", fontsize=10, markerscale=0.4)
plt.tight_layout()
plt.savefig("02_gdp_vs_lifeexp_bubble.png")
plt.close()

# 3. Bar chart: top 10 countries by GDP per capita, 2007
fig, ax = plt.subplots(figsize=(10, 6))
top10 = snap.nlargest(10, "gdpPercap").sort_values("gdpPercap")
colors = [continent_colors[c] for c in top10["continent"]]
ax.barh(top10["country"], top10["gdpPercap"], color=colors)
ax.set_title("Top 10 Wealthiest Countries by GDP per Capita (2007)", fontsize=15, weight="bold")
ax.set_xlabel("GDP per Capita (USD)")
for i, v in enumerate(top10["gdpPercap"]):
    ax.text(v + 500, i, f"${v:,.0f}", va="center", fontsize=9)
plt.tight_layout()
plt.savefig("03_top10_gdp_bar.png")
plt.close()

# 4. Box plot: life expectancy distribution by continent, 2007
fig, ax = plt.subplots(figsize=(10, 6))
order = snap.groupby("continent")["lifeExp"].median().sort_values(ascending=False).index
sns.boxplot(data=snap, x="continent", y="lifeExp", order=order,
            palette=continent_colors, ax=ax)
sns.stripplot(data=snap, x="continent", y="lifeExp", order=order,
              color="black", alpha=0.35, size=4, ax=ax)
ax.set_title("Life Expectancy Spread and Inequality by Continent (2007)", fontsize=15, weight="bold")
ax.set_xlabel("")
ax.set_ylabel("Life Expectancy (years)")
plt.tight_layout()
plt.savefig("04_lifeexp_boxplot.png")
plt.close()

# 5. Heatmap: correlation matrix of numeric variables
fig, ax = plt.subplots(figsize=(7, 6))
corr = snap[["lifeExp", "pop", "gdpPercap"]].corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdYlBu_r", center=0, ax=ax,
            square=True, cbar_kws={"label": "Correlation coefficient"})
ax.set_title("Correlation Between Key Development Indicators (2007)", fontsize=14, weight="bold")
plt.tight_layout()
plt.savefig("05_correlation_heatmap.png")
plt.close()

# 6. Small multiples: life expectancy trend lines per continent (faceted, with country lines faint)
fig, axes = plt.subplots(2, 3, figsize=(15, 8), sharey=True)
axes = axes.flatten()
continents = df["continent"].unique()
for i, cont in enumerate(continents):
    ax = axes[i]
    sub = df[df.continent == cont]
    for country, grp in sub.groupby("country"):
        ax.plot(grp["year"], grp["lifeExp"], color=continent_colors[cont], alpha=0.25, linewidth=1)
    avg = sub.groupby("year")["lifeExp"].mean()
    ax.plot(avg.index, avg.values, color="black", linewidth=2.5, label="Average")
    ax.set_title(cont, fontsize=13, weight="bold")
    ax.set_ylim(20, 85)
axes[-1].axis("off")
fig.suptitle("Country-Level Variation Within Each Continent (1952-2007)", fontsize=16, weight="bold", y=1.02)
fig.text(0.5, -0.02, "Year", ha="center")
fig.text(-0.01, 0.5, "Life Expectancy (years)", va="center", rotation="vertical")
plt.tight_layout()
plt.savefig("06_small_multiples.png", bbox_inches="tight")
plt.close()

print("done")
