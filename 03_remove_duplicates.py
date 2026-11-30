import pandas as pd

# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

df = pd.read_csv("healthdataset1.csv")

print("Original Dataset Shape:", df.shape)


# ==========================================
# STEP 2: CHECK DUPLICATE RECORDS
# ==========================================

print("\nTotal Exact Duplicate Rows:")
print(df.duplicated().sum())

print("\nTotal Duplicate Facility IDs:")
print(df["id"].duplicated().sum())


# ==========================================
# STEP 3: DISPLAY DUPLICATE RECORDS
# ==========================================

duplicates = df[df.duplicated(subset="id", keep=False)]

print("\nDuplicate Records Before Removal:")
print(duplicates.head(10))


# ==========================================
# STEP 4: REMOVE DUPLICATE RECORDS
# ==========================================

before_records = len(df)

df = df.drop_duplicates(subset="id", keep="first")

after_records = len(df)

duplicates_removed = before_records - after_records


# ==========================================
# STEP 5: BEFORE AND AFTER COMPARISON
# ==========================================

comparison = pd.DataFrame({
    "Description": [
        "Records Before Removal",
        "Duplicate Records Removed",
        "Records After Removal"
    ],

    "Count": [
        before_records,
        duplicates_removed,
        after_records
    ]
})

print("\nBefore and After Comparison:")
print(comparison)


# ==========================================
# STEP 6: VERIFY DUPLICATE REMOVAL
# ==========================================

print("\nDuplicate Facility IDs After Cleaning:")
print(df["id"].duplicated().sum())

print("\nFinal Dataset Shape:")
print(df.shape)


# ==========================================
# STEP 7: SAVE CLEANED DATASET
# ==========================================

df.to_csv("healthcare_duplicates_removed.csv", index=False)

print("\nDuplicate Removal Completed!")
print("File saved as healthcare_duplicates_removed.csv")