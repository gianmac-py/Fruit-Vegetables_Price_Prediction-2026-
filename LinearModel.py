import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

def run_model(train, test, features):
  model =LinearRegression().fit(train[features], train["price"])
  y_test = test["price"]
  y_pred = model.predict(test[features])
  naive = test["PRICELAG 1"]

  mae = mean_absolute_error(y_test, y_pred)
  naive_mae = mean_absolute_error(y_test, naive)
  return  {
    "model": model , 
    "y_pred": y_pred, 
    "naive": naive,
    "naive_mae": naive_mae,
    "MAE": mae, 
    "Error_Percentage": mae / y_test.mean() * 100,
    "Naive_Percentage": naive_mae /y_test.mean() * 100,

  }

def plot(dates, y_test, y_pred, naive, commodity):
  plt.figure(figsize=(12,5))
  plt.plot(dates, y_test, label= "Actual" )
  plt.plot(dates, y_pred, label = "Model-Prediction")
  plt.plot(dates, naive, label = "Naive", alpha = 0.5)
  plt.legend()
  plt.title(f"{commodity} prediction")
  plt.savefig(f"{commodity} Prediction Graph.png", dpi = 150, bbox_inches = "tight")
  plt.show()