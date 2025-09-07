import pandas as pd
import numpy as np

def test_forecast_columns():
    y = pd.read_csv("data/sales_weekly.csv")
    assert "demand" in y.columns
    # Simple sanity: demand is positive
    assert (y["demand"] > 0).all()