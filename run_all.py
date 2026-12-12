import pandas as pd
from Datacleaning import load_clean
from Dataprep import prepare
from LinearModel import run_model
from Prediction import predict_next
from main import commodities

rows = []
for commodity in commodities:
    clean = load_clean(commodity)
    train, test, features = prepare(clean)
    r = run_model(train, test, features)
    date, pred, low, high = predict_next(r["model"], clean, features, r["MAE"])
    rows.append({
        "Commodity": commodity,
        "Model error %": round(r["Error_Percentage"], 1),
        "Naive error %": round(r["Naive_Percentage"], 1),
        "Model beats naive": r["Error_Percentage"] < r["Naive_Percentage"],
        "Next month": f"{date:%B %Y}",
        "Prediction": round(pred, 2),
    })

results = pd.DataFrame(rows)
print(results.to_string(index=False))
print()
print(f"Model beat the naive baseline on {results['Model beats naive'].sum()} of {len(results)} commodities")
results.to_csv("results.csv", index=False)
