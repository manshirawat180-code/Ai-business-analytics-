import pandas as pd

def predict_sales(data):

    discount = data["Discount"].iloc[0]
    quantity = data["Quantity"].iloc[0]
    profit = data["Profit"].iloc[0]

    prediction = (
        (quantity * 120)
        + (profit * 1.8)
        - (discount * 300)
    )

    return prediction