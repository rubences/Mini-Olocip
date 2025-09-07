import pandas as pd

def test_cpi_bounds():
    df = pd.read_csv("artifacts/top10_cpi.csv")
    assert (df["CPI"] >= 0).all() and (df["CPI"] <= 100).all()

def test_two_picks():
    picked = pd.read_csv("artifacts/picked.csv")
    assert 1 <= len(picked) <= 2