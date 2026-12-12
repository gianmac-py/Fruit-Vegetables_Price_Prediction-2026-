import pandas as pd 

NumberLag = [1,2,3,12]

def prepare(clean):
  data = clean[["DATE", "price"]].copy()

  #assigning lag for the model:
  for lag in NumberLag:
    data[f"PRICELAG {lag}"] = data["price"].shift(lag)
  data = data.dropna().reset_index(drop = True)

  months = pd.get_dummies(data["DATE"].dt.month, prefix="m", dtype=int, drop_first=True)
  data = pd.concat([data, months], axis=1)

  Features = []
  for lag in NumberLag:
    Features.append(f"PRICELAG {lag}")
  Features += list(months.columns)

  return data.iloc[:-24], data.iloc[-24:], Features





