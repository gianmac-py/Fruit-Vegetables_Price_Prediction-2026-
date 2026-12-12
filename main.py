from Dataprep import prepare
from Datacleaning import load_clean
from LinearModel import run_model,plot
from Prediction import predict_next


# main front:
commodities = [
    "Ampalaya [Bitter gourd]",
    "Ampalaya [Bitter gourd] Native Variety",
    "Chayote",
    "Cucumber, baguio",
    "Eggplant long, purple",
    "Eggplant native, round",
    "Jackfruit green",
    "Okra",
    "Patola [Dishrag gourd], native",
    "Squash",
    "Tomato, ripe",
    "Tomato green",
    "Upo [Bottle gourd]",
]
#In this area, I am giving an ability to the user to
#  find what they looking for and to determine if it's 
# in our dataset or not
if __name__ == "__main__":
  search = input("Search:").strip().lower()
  matches = []
  for word in commodities:
    if search == word.lower():
      matches.append(word)

  if len(matches) == 0 :
    print("We can't find what you're looking for")
  elif len(matches) > 1:
    print("Be more specific, I found:", *matches, sep="\n  ")
  else:
    commodity = matches[0]
    clean = load_clean(commodity)
    train, test, features = prepare(clean)
    r = run_model(train, test, features)

    print(f"Model MAE: {r['MAE']:.2f} ({r['Error_Percentage']:.1f}%)")
    print(f"Naive MAE: {r['naive_mae']:.2f} ({r['Naive_Percentage']:.1f}%)")
    date, pred, low, high = predict_next(r["model"], clean, features, r["MAE"])
    print(f"Prediction for {date:%B %Y}: {pred:.2f}  (range {low:.2f} to {high:.2f})")
    plot(test["DATE"], test["price"], r["y_pred"], r["naive"], commodity)


