# Week 2 — Advanced Data Visualization and Storytelling with Python

Virtual Data Science with Python Apprentice Internship

## Overview
This project builds a data storytelling narrative around the Gapminder dataset
(life expectancy, GDP per capita, and population for 142 countries, 1952-2007).
Six visualizations trace a story arc from global trend -> relationship -> outliers ->
distribution -> correlation -> country-level detail.

## Contents
- `gen_viz.py` — Python script that generates all six visualizations (Matplotlib/Seaborn)
- `gapminder.csv` — dataset used (sourced from Plotly Express's built-in Gapminder data)
- `visualizations/` — all six PNG charts
- `Week2_Data_Visualization_Storytelling_Report.docx` — full written report with narrative,
  methodology, and business/scientific implications

## How to run
```bash
pip install pandas matplotlib seaborn plotly
python gen_viz.py
```

## Visualizations
1. Line chart — average life expectancy by continent over time
2. Bubble chart — GDP per capita vs. life expectancy (2007), sized by population
3. Bar chart — top 10 countries by GDP per capita (2007)
4. Box plot — life expectancy distribution by continent (2007)
5. Heatmap — correlation between life expectancy, population, GDP per capita
6. Small multiples — individual country trajectories by continent
