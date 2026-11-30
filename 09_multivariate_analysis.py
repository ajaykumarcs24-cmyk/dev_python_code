import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

df = pd.read_csv("healthdataset1.csv")

# Remove duplicate facility IDs
df = df.drop_duplicates(subset="id", keep="first")

print("Dataset Shape:", df.shape)

# Create charts folder
os.makedirs("charts", exist_ok=True)


# ==========================================
# STEP 2: SELECT VARIABLES
# ==========================================

# Select required columns
data = df[
    ["adm1_name", "amenity", "operator_type"]
].copy()

# Handle missing values
data = data.fillna("Unknown")

# Remove extra spaces
for col in data.columns:
    data[col] = data[col].astype(str).str.strip()

print("\nSelected Variables:")
print(data.head())


# ==========================================
# ANALYSIS 1:
# STATE + FACILITY TYPE + OPERATOR TYPE
# ==========================================

# Count combinations of three variables
multivariate_summary = (
    data.groupby(
        ["adm1_name", "amenity", "operator_type"]
    )
    .size()
    .reset_index(name="Facility_Count")
)

print("\nMultivariate Summary:")
print(multivariate_summary.head(20))


# ==========================================
# STEP 3: DISPLAY TOP COMBINATIONS
# ==========================================

top_combinations = multivariate_summary.sort_values(
    by="Facility_Count",
    ascending=False
).head(15)

print("\nTop 15 Combinations:")
print(top_combinations)


# Save summary table
top_combinations.to_csv(
    "healthcare_multivariate_summary.csv",
    index=False
)


# ==========================================
# ANALYSIS 2: MULTIVARIATE BUBBLE CHART
# ==========================================

# Select top 5 states
top_states = data["adm1_name"].value_counts().head(5).index

# Select top 5 facility types
top_facilities = data["amenity"].value_counts().head(5).index

# Select top 3 operator types
top_operators = data["operator_type"].value_counts().head(3).index

# Filter data
filtered_data = data[
    data["adm1_name"].isin(top_states) &
    data["amenity"].isin(top_facilities) &
    data["operator_type"].isin(top_operators)
]

# Count combinations
bubble_data = (
    filtered_data.groupby(
        ["adm1_name", "amenity", "operator_type"]
    )
    .size()
    .reset_index(name="Facility_Count")
)

print("\nBubble Chart Data:")
print(bubble_data.head(20))


# Create bubble chart
plt.figure(figsize=(14, 8))

sns.scatterplot(
    data=bubble_data,
    x="adm1_name",
    y="amenity",
    size="Facility_Count",
    hue="operator_type",
    sizes=(50, 1000),
    alpha=0.7
)

plt.title(
    "Healthcare Facilities by State, Facility Type and Operator"
)

plt.xlabel("State")
plt.ylabel("Healthcare Facility Type")

plt.xticks(rotation=45)

plt.legend(
    bbox_to_anchor=(1.05, 1),
    loc="upper left"
)

plt.tight_layout()

plt.savefig(
    "charts/09_multivariate_bubble_chart.png"
)

plt.show()


# ==========================================
# ANALYSIS 3: MULTIVARIATE HEATMAP
# ==========================================

# Create combination of facility type and operator
data["Facility_Operator"] = (
    data["amenity"] + " - " + data["operator_type"]
)

# Select top 10 combinations
top_combinations = (
    data["Facility_Operator"]
    .value_counts()
    .head(10)
    .index
)

heatmap_data = data[
    data["Facility_Operator"].isin(top_combinations)
]

# Select top 10 states
top_states = data["adm1_name"].value_counts().head(10).index

heatmap_data = heatmap_data[
    heatmap_data["adm1_name"].isin(top_states)
]

# Create cross-tabulation
heatmap_table = pd.crosstab(
    heatmap_data["adm1_name"],
    heatmap_data["Facility_Operator"]
)

print("\nMultivariate Heatmap Table:")
print(heatmap_table)


# Create heatmap
plt.figure(figsize=(14, 8))

sns.heatmap(
    heatmap_table,
    annot=True,
    fmt="d",
    cmap="YlGnBu"
)

plt.title(
    "Healthcare Facility Distribution by State and Operator Type"
)

plt.xlabel("Facility Type and Operator Type")
plt.ylabel("State")

plt.tight_layout()

plt.savefig(
    "charts/10_multivariate_heatmap.png"
)

plt.show()


# ==========================================
# STEP 4: FINAL OUTPUT
# ==========================================

print("\nMultivariate Analysis Completed!")

print("\nCharts saved in the charts folder.")

print("\nSummary saved as healthcare_multivariate_summary.csv")