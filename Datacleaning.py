import pandas as pd
from pathlib import Path
PATH = Path(__file__).parent / "data" / "Fruit Vegetables- Wholesale Selling Prices of Agricultural Commodities.csv"

def load_clean(commodity):
    Dataset = pd.read_csv(PATH, sep=None, na_values="..", skiprows=1, engine="python")

    #We're deleting the annual columns in the Dataset since we only gonna use the months columns:
    annual = []
    for columns in Dataset.columns:
        if "Annual" in columns:
            annual.append(columns)
    monthsOnly = Dataset.drop(columns= annual)

    #Reducing columns for better visualization:
    WidedDataset = monthsOnly.melt(id_vars=["Geolocation", "Commodity"], var_name="year-month", value_name="price")

    #Adding a Date column
    WidedDataset["DATE"] = pd.to_datetime(WidedDataset["year-month"], format="%Y %B")

    CleanedDataset = WidedDataset[(WidedDataset["Geolocation"] == "PHILIPPINES") & (WidedDataset["Commodity"] == commodity)].dropna()

    #If you would wish to see it first on CSV format, Just remove the "#" in this line: 
    #CleanedDataset.to_csv("CleanedDataSet.csv", index = False, columns = ["Geolocation", "Commodity", "price", "DATE"])
    
    series = CleanedDataset.set_index("DATE")["price"].sort_index()
    series = series.asfreq("MS").interpolate()          # fill missing months
    return series.reset_index() # columns remain: DATE and price
