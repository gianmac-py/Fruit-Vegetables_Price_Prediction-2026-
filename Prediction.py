import pandas as pd
from Dataprep import NumberLag

def predict_next(model, clean, features, mae):
  prices = clean.set_index("DATE")["price"]
  nextdate = prices.index.max() + pd.DateOffset(months=1)
  row ={}
  for number in NumberLag:
    row [f"PRICELAG {number}"] = prices[nextdate - pd.DateOffset(months= number)]

  for c in features:
    if c.startswith("m_"):
      row[c] = 1 if c == f"m_{nextdate.month}" else 0

  x_next = pd.DataFrame([row])[features]
  prediction = model.predict(x_next)[0]
  return nextdate, prediction, prediction - mae, prediction + mae 

