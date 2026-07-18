import pandas as pd
from utils import dataset_info

df = pd.DataFrame({
    "Name": ["A", "B"],
    "Sales": [100, 200]
})

print(dataset_info(df))