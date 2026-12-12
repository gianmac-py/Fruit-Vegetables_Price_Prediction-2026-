# Fruit Vegetable Price Prediction

A small Python project that predicts the next month's national wholesale price of a fruit vegetable in the Philippines, using a linear regression on past prices.

Type the name of a commodity (for example `Okra`) and the program prints the model's error, compares it with a naive baseline, predicts next month's price with a rough range, and plots the last 24 months.

## Data

> **Note on the data source:** The dataset used in this project comes from the **Philippine Statistics Authority (PSA)**. All price data belongs to the PSA. This project only analyzes it and is not affiliated with or endorsed by the PSA.

Monthly wholesale selling prices of fruit vegetables, 2010 to 2026, from the Philippine Statistics Authority's agricultural commodity price data. The program uses the national ("PHILIPPINES") rows only and drops the annual columns.

Put the CSV in a `data/` folder next to the code. It covers 13 commodities: ampalaya (two varieties), chayote, baguio cucumber, two eggplant varieties, green jackfruit, okra, patola, squash, ripe tomato, green tomato and upo.

## How it works

1. **Cleaning** (`Datacleaning.py`): reshapes the monthly columns into rows, builds a date column, keeps one commodity, and fills missing months by interpolation so every row is exactly one month apart.
2. **Features** (`Dataprep.py`): the price 1, 2, 3 and 12 months earlier, plus month-of-year dummy columns for seasonality.
3. **Model** (`LinearModel.py`): linear regression trained on everything except the last 24 months, which are held out for testing (a time-ordered split, not a random one).
4. **Baseline**: a "naive" forecast that predicts next month's price will equal this month's. A model is only useful if it beats this.
5. **Prediction** (`Prediction.py`): predicts the month after the latest data point, with a rough range of the prediction plus or minus the model's average error.

## Run it

```
pip install -r requirements.txt
python main.py
```

Then type a commodity name exactly as listed above (case does not matter).

To compare all 13 commodities at once:

```
python run_all.py
```

## Results

Error is the average absolute error divided by the average price in the 24-month test period (lower is better).

### How to read the comparison

The naive forecast says "next month's price will be the same as this month's." It is the laziest possible guess, so it is the bar the model has to clear. Both numbers are errors, and a lower error is better:

- **Naive error higher than model error:** the model makes better predictions than the lazy guess, so it adds something. This happened for 11 of the 13 commodities.
- **Naive error lower than model error:** the lazy guess did better, so the model adds nothing for that commodity. This happened for Ampalaya Native Variety (model 19.4%, naive 17.5%) and Upo (model 12.4%, naive 11.6%).

| Commodity | Model error | Naive error | Model better? |
|---|---|---|---|
| Ampalaya [Bitter gourd] | 12.1% | 14.4% | Yes |
| Ampalaya [Bitter gourd] Native Variety | 19.4% | 17.5% | No |
| Chayote | 23.8% | 25.6% | Yes |
| Cucumber, baguio | 21.3% | 22.0% | Yes |
| Eggplant long, purple | 13.3% | 18.9% | Yes |
| Eggplant native, round | 14.3% | 17.3% | Yes |
| Jackfruit green | 12.9% | 13.5% | Yes |
| Okra | 16.2% | 17.9% | Yes |
| Patola [Dishrag gourd], native | 7.2% | 7.9% | Yes |
| Squash | 15.6% | 17.0% | Yes |
| Tomato, ripe | 25.9% | 30.6% | Yes |
| Tomato green | 25.9% | 28.4% | Yes |
| Upo [Bottle gourd] | 12.4% | 11.6% | No |

The model beats the naive baseline on 11 of 13 commodities, but usually by only 1 to 3 percentage points. The clearest gain is long purple eggplant (13.3% against 18.9%). For ampalaya native variety and upo, simply repeating last month's price did better.

## Limitations

- Only national average prices are used. Regional and provincial prices are ignored.
- The model is a plain linear regression on past prices. It does not know about weather, typhoons, fuel costs or supply shocks, which drive vegetable prices.
- The test period is only 24 months, so the error figures are noisy.
- Missing months were filled by interpolation, which smooths over real gaps.
- The predicted range (prediction plus or minus the average error) is a rough guide, not a statistical confidence interval.

## Possible next steps

- Try other models (random forest, gradient boosting) and compare them with this baseline.
- Test over several time windows instead of a single 24-month split.
- Add outside data such as rainfall or typhoon records.
- Predict by region.

## Developer Takeaway / Learned Skills

- Learned how to clean data: reshaping wide monthly columns into rows, handling missing values (`..` markers), parsing dates, filtering to one commodity and filling missing months so every row is one month apart.
- Learned how a data pipeline works: cleaning, feature preparation, model training, evaluation and prediction as separate steps, each in its own file and function.
- Got familiarized with the Linear Regression model: training it with scikit-learn and reading its predictions.
- Data interpretation: reading error percentages, comparing the model with a baseline, and reporting honestly where the model does and does not help.
- Feature engineering for time series: lag features (1, 2, 3 and 12 months back) and month-of-year dummy variables for seasonality.
- Time-series evaluation: a time-ordered train/test split (the last 24 months held out) instead of a random one, and a naive baseline to measure against.
- Model evaluation: mean absolute error (MAE) and error as a percentage of the average price.
- Writing modular code: functions, imports between files, and avoiding circular imports.
- Debugging: tracing `KeyError`, `IndentationError` and mismatched column names across files.
- Version control and documentation: using Git and GitHub, and writing a README with results and limitations.

## Files

| File | Purpose |
|---|---|
| `main.py` | Search prompt and program flow |
| `Datacleaning.py` | Loads and cleans the CSV for one commodity |
| `Dataprep.py` | Builds lag and month features, splits train and test |
| `LinearModel.py` | Trains the model, computes errors, draws the plot |
| `Prediction.py` | Predicts the next month |
| `run_all.py` | Runs every commodity and prints the comparison table |
