import pandas as pd
import numpy as np

# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

df = pd.read_csv("healthdataset1.csv")

print("Original Dataset Shape:", df.shape)


# ==========================================
# STEP 2: DISPLAY DATA TYPES BEFORE
# ==========================================

print("\nData Types Before Correction:")
print(df.dtypes)


# ==========================================
# STEP 3: CORRECT DATA TYPES
# ==========================================

# Convert facility ID into string
df["id"] = df["id"].astype("string")

# Convert geographical coordinates into numeric
if "latitude" in df.columns:
    df["latitude"] = pd.to_numeric(
        df["latitude"], errors="coerce"
    )

if "longitude" in df.columns:
    df["longitude"] = pd.to_numeric(
        df["longitude"], errors="coerce"
    )

# Convert healthcare capacity into numeric
if "capacity_persons" in df.columns:
    df["capacity_persons"] = pd.to_numeric(
        df["capacity_persons"], errors="coerce"
    )

# Convert healthcare facility names into string
if "name_en" in df.columns:
    df["name_en"] = df["name_en"].astype("string")

# Convert healthcare facility type into string
if "healthcare" in df.columns:
    df["healthcare"] = df["healthcare"].astype("string")

# Convert operator type into string
if "operator_type" in df.columns:
    df["operator_type"] = df["operator_type"].astype("string")


# ==========================================
# STEP 4: DISPLAY DATA TYPES AFTER
# ==========================================

print("\nData Types After Correction:")
print(df.dtypes)


# ==========================================
# STEP 5: BEFORE AND AFTER COMPARISON
# ==========================================

comparison = pd.DataFrame({
    "Before": pd.read_csv("healthdataset1.csv").dtypes,
    "After": df.dtypes
})

print("\nData Type Comparison:")
print(comparison)


# ==========================================
# STEP 6: CHECK INVALID NUMERICAL VALUES
# ==========================================

print("\nMissing Values After Type Conversion:")
print(df.isnull().sum())


# ==========================================
# STEP 7: SAVE CORRECTED DATASET
# ==========================================

df.to_csv("healthcare_corrected_datatypes.csv", index=False)

print("\nData Type Correction Completed!")
print("File saved as healthcare_corrected_datatypes.csv")