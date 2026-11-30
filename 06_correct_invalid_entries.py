import pandas as pd
import numpy as np
import json

# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

df = pd.read_csv("healthdataset1.csv")

print("Original Dataset Shape:", df.shape)


# ==========================================
# STEP 2: IDENTIFY INVALID TEXT ENTRIES
# ==========================================

# Common invalid text values
invalid_text_values = [
    "",
    " ",
    "N/A",
    "NA",
    "NULL",
    "null",
    "None",
    "-"
]

# Replace invalid text values with missing values
for col in df.select_dtypes(include="object").columns:

    df[col] = df[col].astype("string").str.strip()

    df[col] = df[col].replace(
        invalid_text_values,
        pd.NA
    )


# ==========================================
# STEP 3: CHECK INVALID FACILITY IDs
# ==========================================

invalid_ids = df[
    df["id"].isna() |
    (df["id"].str.strip() == "")
]

print("\nInvalid Facility IDs:")
print(invalid_ids[["id", "name"]].head(10))

invalid_id_count = len(invalid_ids)


# ==========================================
# STEP 4: CORRECT INVALID NUMERICAL VALUES
# ==========================================

# Convert capacity into numeric
df["capacity_persons"] = pd.to_numeric(
    df["capacity_persons"],
    errors="coerce"
)

# Identify negative capacity values
invalid_capacity = df[
    df["capacity_persons"] < 0
]

print("\nInvalid Capacity Values:")
print(invalid_capacity[["name", "capacity_persons"]].head(10))

invalid_capacity_count = len(invalid_capacity)

# Correct negative capacity values
df.loc[
    df["capacity_persons"] < 0,
    "capacity_persons"
] = np.nan


# ==========================================
# STEP 5: CHECK INVALID HEALTHCARE CATEGORIES
# ==========================================

# Standardize category text to lowercase
for col in ["amenity", "healthcare", "operator_type"]:

    df[col] = df[col].str.lower()

# Display available healthcare categories
print("\nHealthcare Categories:")
print(df["healthcare"].value_counts(dropna=False).head(20))

print("\nAmenity Categories:")
print(df["amenity"].value_counts(dropna=False).head(20))

print("\nOperator Types:")
print(df["operator_type"].value_counts(dropna=False))


# ==========================================
# STEP 6: VALIDATE GEOGRAPHICAL COORDINATES
# ==========================================

def validate_bbox(value):

    try:
        data = json.loads(value)

        xmin = float(data["xmin"])
        ymin = float(data["ymin"])
        xmax = float(data["xmax"])
        ymax = float(data["ymax"])

        # Check coordinate limits
        if not (
            -180 <= xmin <= 180 and
            -180 <= xmax <= 180 and
            -90 <= ymin <= 90 and
            -90 <= ymax <= 90
        ):
            return False

        # Check coordinate order
        if xmin > xmax or ymin > ymax:
            return False

        return True

    except:
        return False


# Identify invalid bbox values
invalid_bbox = df[
    ~df["bbox"].apply(validate_bbox)
]

print("\nInvalid Geographical Entries:")
print(invalid_bbox[["name", "bbox"]].head(10))

invalid_bbox_count = len(invalid_bbox)

# Correct invalid bbox entries
df.loc[
    ~df["bbox"].apply(validate_bbox),
    "bbox"
] = np.nan


# ==========================================
# STEP 7: REMOVE RECORDS WITH INVALID IDs
# ==========================================

before_records = len(df)

df = df.dropna(subset=["id"])

after_records = len(df)

records_removed = before_records - after_records


# ==========================================
# STEP 8: BEFORE AND AFTER COMPARISON
# ==========================================

comparison = pd.DataFrame({
    "Invalid Entries Identified": [
        invalid_id_count,
        invalid_capacity_count,
        invalid_bbox_count
    ],

    "Correction Method": [
        "Removed records with missing IDs",
        "Replaced negative capacity with missing value",
        "Replaced invalid bbox with missing value"
    ]
}, index=[
    "Facility ID",
    "Capacity",
    "Geographical Coordinates"
])

print("\nInvalid Entries Before and After Correction:")
print(comparison)


# ==========================================
# STEP 9: FINAL DATASET INFORMATION
# ==========================================

print("\nRecords Before Cleaning:", before_records)
print("Records After Cleaning:", after_records)
print("Records Removed:", records_removed)

print("\nFinal Dataset Shape:")
print(df.shape)


# ==========================================
# STEP 10: SAVE CLEANED DATASET
# ==========================================

df.to_csv(
    "healthcare_invalid_entries_corrected.csv",
    index=False
)

print("\nInvalid Entry Correction Completed!")
print("File saved as healthcare_invalid_entries_corrected.csv")