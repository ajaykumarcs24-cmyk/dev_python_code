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
# ANALYSIS 1: STATE VS FACILITY TYPE
# ==========================================

# Select top 5 states
top_states = df["adm1_name"].value_counts().head(5).index

state_data = df[df["adm1_name"].isin(top_states)]

# Create cross-tabulation
state_facility = pd.crosstab(
    state_data["adm1_name"],
    state_data["amenity"]
)

print("\nState vs Facility Type:")
print(state_facility)

# Select top 5 facility types
top_facilities = df["amenity"].value_counts().head(5).index

state_facility = state_facility[
    top_facilities.intersection(state_facility.columns)
]

# Create stacked bar chart
state_facility.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 6)
)

plt.title("Healthcare Facility Types Across Top 5 States")
plt.xlabel("State")
plt.ylabel("Number of Facilities")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/05_state_vs_facility_type.png")
plt.show()


# ==========================================
# ANALYSIS 2: FACILITY TYPE VS OPERATOR TYPE
# ==========================================

facility_operator = pd.crosstab(
    df["amenity"],
    df["operator_type"]
)

print("\nFacility Type vs Operator Type:")
print(facility_operator)

# Select top 5 facility types
top_facilities = df["amenity"].value_counts().head(5).index

facility_operator = facility_operator.loc[
    facility_operator.index.intersection(top_facilities)
]

# Create stacked bar chart
facility_operator.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 6)
)

plt.title("Healthcare Facility Type vs Operator Type")
plt.xlabel("Healthcare Facility Type")
plt.ylabel("Number of Facilities")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/06_facility_vs_operator.png")
plt.show()


# ==========================================
# ANALYSIS 3: STATE VS HEALTHCARE SPECIALITY
# GROUPED BAR CHART
# ==========================================

# Select top 5 states
top_states = df["adm1_name"].value_counts().head(5).index

# Select top 5 specialities
top_specialities = (
    df["healthcare_speciality"]
    .value_counts()
    .head(5)
    .index
)

# Filter dataset
speciality_data = df[
    df["adm1_name"].isin(top_states) &
    df["healthcare_speciality"].isin(top_specialities)
]

# Create cross-tabulation
state_speciality = pd.crosstab(
    speciality_data["adm1_name"],
    speciality_data["healthcare_speciality"]
)

print("\nState vs Healthcare Speciality:")
print(state_speciality)

# Create grouped bar chart
state_speciality.plot(
    kind="bar",
    figsize=(12, 6),
    width=0.8
)

plt.title("Healthcare Specialities Across Top 5 States")
plt.xlabel("State")
plt.ylabel("Number of Healthcare Facilities")
plt.xticks(rotation=45)
plt.legend(title="Healthcare Speciality")

plt.tight_layout()
plt.savefig("charts/07_state_vs_speciality.png")
plt.show()


# ==========================================
# ANALYSIS 4: FACILITY TYPE VS SPECIALITY
# GROUPED BAR CHART
# ==========================================

# Select top 5 facility types
top_facilities = df["amenity"].value_counts().head(5).index

# Select top 5 specialities
top_specialities = (
    df["healthcare_speciality"]
    .value_counts()
    .head(5)
    .index
)

# Filter dataset
facility_speciality_data = df[
    df["amenity"].isin(top_facilities) &
    df["healthcare_speciality"].isin(top_specialities)
]

# Create cross-tabulation
facility_speciality = pd.crosstab(
    facility_speciality_data["amenity"],
    facility_speciality_data["healthcare_speciality"]
)

print("\nFacility Type vs Healthcare Speciality:")
print(facility_speciality)

# Create grouped bar chart
facility_speciality.plot(
    kind="bar",
    figsize=(12, 6),
    width=0.8
)

plt.title("Facility Type vs Healthcare Speciality")
plt.xlabel("Facility Type")
plt.ylabel("Number of Healthcare Facilities")
plt.xticks(rotation=45)
plt.legend(title="Healthcare Speciality")

plt.tight_layout()
plt.savefig("charts/08_facility_vs_speciality.png")
plt.show()


# ==========================================
# FINAL OUTPUT
# ==========================================

print("\nBivariate Analysis Completed!")
print("All four charts saved in the charts folder.")