import pandas as pd
def clean_rentals(df):
	df["rental_date"] = pd.to_datetime(df["rental_date"])
	df["return_date"] = pd.to_datetime(df["return_date"])
	df["rental_duration"] = (df["return_date"] - df["rental_date"]).dt.days
	return df