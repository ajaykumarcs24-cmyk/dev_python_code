# 11_statistical_analysis.py
# Statistical Analysis of Healthcare Facilities in India

import pandas as pd
import os

# --------------------------------------------------
# 1. Load the dataset
# --------------------------------------------------

df = pd.read_csv("healthdataset1.csv")

print("Original Dataset Shape:", df.shape)

# Remove duplicate facility IDs for reliable counting
if "id" in df.columns:
    df = df.drop_duplicates(subset="id", keep="first")

print("Dataset Shape After Removing Duplicate IDs:", df.shape)


# --------------------------------------------------
# 2. Overall Statistical Summary
# --------------------------------------------------

print("\n========== OVERALL STATISTICAL SUMMARY ==========")

print("Total Healthcare Facilities:", len(df))
print("Total Number of Columns:", len(df.columns))

statistical_summary = df.describe(include="all").transpose()

print(statistical_summary)

statistical_summary.to_csv("healthcare_statistical_summary.csv")


# --------------------------------------------------
# 3. Missing Values and Data Completeness
# --------------------------------------------------

print("\n========== DATA COMPLETENESS ==========")

missing_values = df.isnull().sum()
missing_percentage = (missing_values / len(df)) * 100

data_quality = pd.DataFrame({
    "Missing Values": missing_values,
    "Missing Percentage": missing_percentage,
    "Available Values": df.notnull().sum(),
    "Unique Values": df.nunique()
})

data_quality = data_quality.sort_values(
    by="Missing Percentage",
    ascending=False
)

print(data_quality)

data_quality.to_csv("healthcare_data_completeness.csv")


# --------------------------------------------------
# 4. Statistical Summary of Facility Distribution
# --------------------------------------------------

print("\n========== FACILITY DISTRIBUTION BY STATE ==========")

if "adm1_name" in df.columns:

    state_counts = df["adm1_name"].fillna("Unknown").value_counts()

    state_statistics = pd.DataFrame({
        "Number of Facilities": state_counts
    })

    state_statistics["Percentage"] = (
        state_statistics["Number of Facilities"]
        / state_statistics["Number of Facilities"].sum()
    ) * 100

    print(state_statistics)

    print("\nStatistical Measures:")

    print("Mean:", state_counts.mean())
    print("Median:", state_counts.median())
    print("Standard Deviation:", state_counts.std())
    print("Minimum:", state_counts.min())
    print("Maximum:", state_counts.max())

    state_statistics.to_csv(
        "healthcare_state_statistics.csv"
    )


# --------------------------------------------------
# 5. Statistical Summary of Facility Types
# --------------------------------------------------

print("\n========== FACILITY TYPE STATISTICS ==========")

if "amenity" in df.columns:

    facility_counts = df["amenity"].fillna("Unknown").value_counts()

    facility_statistics = pd.DataFrame({
        "Facility Type Count": facility_counts
    })

    facility_statistics["Percentage"] = (
        facility_statistics["Facility Type Count"]
        / facility_statistics["Facility Type Count"].sum()
    ) * 100

    print(facility_statistics)

    facility_statistics.to_csv(
        "healthcare_facility_type_statistics.csv"
    )


# --------------------------------------------------
# 6. Numerical Column Statistics
# --------------------------------------------------

print("\n========== NUMERICAL COLUMN STATISTICS ==========")

# Convert capacity to numeric if the column exists
if "capacity_persons" in df.columns:
    df["capacity_persons"] = pd.to_numeric(
        df["capacity_persons"],
        errors="coerce"
    )

# Exclude ID and administrative codes because they are identifiers,
# not meaningful numerical measurements.
meaningful_numeric_columns = [
    "capacity_persons"
]

available_numeric_columns = [
    column for column in meaningful_numeric_columns
    if column in df.columns
]

if available_numeric_columns:

    numeric_summary = df[available_numeric_columns].describe()

    print(numeric_summary)

    numeric_summary.to_csv(
        "healthcare_numeric_statistics.csv"
    )

else:
    print("No meaningful numerical measurement columns found.")


# --------------------------------------------------
# 7. Save Statistical Analysis Results
# --------------------------------------------------

print("\n========== STATISTICAL ANALYSIS COMPLETED ==========")

print("The following files have been created:")
print("1. healthcare_statistical_summary.csv")
print("2. healthcare_data_completeness.csv")
print("3. healthcare_state_statistics.csv")
print("4. healthcare_facility_type_statistics.csv")
print("5. healthcare_numeric_statistics.csv")

print("\nStatistical analysis completed successfully.")