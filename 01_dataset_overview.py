import pandas as pd
import numpy as np
import json

# Load dataset
df = pd.read_csv("healthdataset1.csv")

# Display dataset information
print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nData Types:")
print(df.dtypes)