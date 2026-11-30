import pandas as pd

# Load the dataset
df = pd.read_csv("healthdataset1.csv")

# Check missing values
missing_values = df.isnull().sum()

print("Missing Values:")
print(missing_values[missing_values > 0])