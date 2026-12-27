[Français](README.md) | **English** | [Português](README.pt.md)

# Used Vehicle Price Analysis

**Question:** what drives the asking price of a used vehicle?

Exploratory analysis of **51,525 listings** posted between May 2018 and April 2019, with an interactive web app.

**[Open the app](https://analise-dados-veiculos.onrender.com/?lang=en)** (free hosting: the first load can take a few minutes)

## Findings

### 1. Odometer reading weighs heavily on price
The median price falls from $20,500 (0 to 50,000 on the odometer) to $4,500 (over 200,000).

![Median price by odometer reading](images/price_by_odometer_en.png)

### 2. Trucks and pickups are the most expensive
Their median prices are $15,300 and $14,400, compared with about $6,000 for a sedan.

![Median price by vehicle type](images/price_by_type_en.png)

### 3. 4x4 vehicles are listed at higher prices
The gap in median price is 116% for pickups, 72% for trucks and 22% for SUVs.

![Median price of 4x4 and other vehicles](images/price_by_4wd_en.png)

## Data preparation

| Issue | Decision |
|---|---|
| 798 listings priced at $1, mostly recent vehicles | Likely placeholder prices: only prices from $500 to $100,000 are kept in the charts above (1,086 listings removed, or 2.1%) |
| `is_4wd` contains only 1 or an empty value | Empty read as "not 4x4" |
| Missing `model_year` and `cylinders` | Median by model |
| Missing `odometer` | Notebook: median by model and year. Charts above: listings without a reading are left out of the first chart |
| Missing `paint_color` | `unknown` category |

## Limitations

- These are asking prices, not sale prices.
- The gaps show association, not cause. Vehicle age and condition also play a part.
- The file does not state the currency or the odometer unit.

## Tools

Python, pandas, Plotly Express, Matplotlib, Streamlit, Jupyter Notebook

## Structure

```
app.py                       Streamlit app
notebooks/EDA.ipynb          Cleaning and exploratory analysis (in Portuguese)
scripts/generate_charts.py   Charts on this page
vehicles.csv                 Data
```

## Running it

```bash
pip install -r requirements.txt matplotlib
streamlit run app.py
python scripts/generate_charts.py
```

---
Project by Jorge Manoel Serafim, completed as part of the TripleTen data analysis program.
