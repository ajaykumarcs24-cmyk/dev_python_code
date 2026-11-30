import pandas as pd
import numpy as np

# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

df = pd.read_csv("healthdataset1.csv")

print("Original Dataset Shape:", df.shape)


# ==========================================
# STEP 2: IDENTIFY NUMERICAL COLUMNS
# ==========================================

numerical_columns = df.select_dtypes(
    include=np.number
).columns

print("\nNumerical Columns:")
print(list(numerical_columns))


# ==========================================
# STEP 3: DETECT OUTLIERS USING IQR
# ==========================================

outlier_results = []

for col in numerical_columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower_limit) |
        (df[col] > upper_limit)
    ]

    outlier_results.append({
        "Column": col,
        "Q1": Q1,
        "Q3": Q3,
        "IQR": IQR,
        "Lower Limit": lower_limit,
        "Upper Limit": upper_limit,
        "Outliers": len(outliers)
    })


# ==========================================
# STEP 4: DISPLAY OUTLIER SUMMARY
# ==========================================

outlier_summary = pd.DataFrame(outlier_results)

print("\nOutlier Detection Summary:")
print(outlier_summary)


# ==========================================
# STEP 5: HANDLE OUTLIERS USING CAPPING
# ==========================================

df_cleaned = df.copy()

for col in numerical_columns:

    Q1 = df_cleaned[col].quantile(0.25)
    Q3 = df_cleaned[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    # Replace values below lower limit
    df_cleaned[col] = df_cleaned[col].clip(
        lower=lower_limit,
        upper=upper_limit
    )


# ==========================================
# STEP 6: BEFORE AND AFTER COMPARISON
# ==========================================

comparison = []

for col in numerical_columns:

    before = (
        (df[col] < df[col].quantile(0.25) -
         1.5 * (df[col].quantile(0.75) -
                df[col].quantile(0.25))) |
        (df[col] > df[col].quantile(0.75) +
         1.5 * (df[col].quantile(0.75) -
                df[col].quantile(0.25)))
    ).sum()

    Q1 = df_cleaned[col].quantile(0.25)
    Q3 = df_cleaned[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    after = (
        (df_cleaned[col] < lower_limit) |
        (df_cleaned[col] > upper_limit)
    ).sum()

    comparison.append({
        "Column": col,
        "Outliers Before": before,
        "Outliers After": after
    })

comparison_df = pd.DataFrame(comparison)

print("\nBefore and After Outlier Handling:")
print(comparison_df)


# ==========================================
# STEP 7: SAVE CLEANED DATASET
# ==========================================

df_cleaned.to_csv(
    "healthcare_outliers_handled.csv",
    index=False
)

print("\nOutlier Handling Completed!")
print("File saved as healthcare_outliers_handled.csv")