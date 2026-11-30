import pandas as pd
import matplotlib.pyplot as plt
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
# ANALYSIS 1: HEALTHCARE FACILITY TYPES
# ==========================================

facility_types = df["amenity"].value_counts().head(10)

print("\nHealthcare Facility Types:")
print(facility_types)

# Create bar chart
plt.figure(figsize=(10, 6))

facility_types.plot(kind="bar")

plt.title("Distribution of Healthcare Facility Types")
plt.xlabel("Healthcare Facility Type")
plt.ylabel("Number of Facilities")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/01_facility_types.png")
plt.show()

# Interpretation
print("\nINTERPRETATION:")
print("Why this chart: A bar chart is suitable for comparing categories.")

print("Pattern Observed:")
print("The chart shows the frequency of different healthcare facility types.")

print("Conclusion:")
print("The most frequent category represents the most commonly recorded facility type.")


# ==========================================
# ANALYSIS 2: HEALTHCARE SPECIALITIES
# ==========================================

specialities = df["healthcare_speciality"].value_counts().head(10)

print("\nTop Healthcare Specialities:")
print(specialities)

# Create bar chart
plt.figure(figsize=(10, 6))

specialities.plot(kind="bar")

plt.title("Top 10 Healthcare Specialities")
plt.xlabel("Healthcare Speciality")
plt.ylabel("Number of Facilities")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/02_healthcare_specialities.png")
plt.show()

# Interpretation
print("\nINTERPRETATION:")
print("Why this chart: A bar chart helps compare the frequency of specialities.")

print("Pattern Observed:")
print("The chart displays the most frequently recorded healthcare specialities.")

print("Conclusion:")
print("The highest frequency indicates the speciality most commonly recorded in the dataset.")


# ==========================================
# ANALYSIS 3: HEALTHCARE FACILITIES BY STATE
# ==========================================

state_facilities = df["adm1_name"].value_counts().head(10)

print("\nTop 10 States by Healthcare Facilities:")
print(state_facilities)

# Create bar chart
plt.figure(figsize=(12, 6))

state_facilities.plot(kind="bar")

plt.title("Top 10 States by Healthcare Facilities")
plt.xlabel("State")
plt.ylabel("Number of Facilities")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/03_facilities_by_state.png")
plt.show()

# Interpretation
print("\nINTERPRETATION:")
print("Why this chart: A bar chart compares healthcare facility counts across states.")

print("Pattern Observed:")
print("The chart shows which states have the highest number of recorded facilities.")

print("Conclusion:")
print("States with higher counts have more healthcare facilities recorded in this dataset.")


# ==========================================
# ANALYSIS 4: OPERATOR TYPE DISTRIBUTION
# ==========================================

operator_types = df["operator_type"].value_counts().head(10)

print("\nOperator Type Distribution:")
print(operator_types)

# Create bar chart
plt.figure(figsize=(10, 6))

operator_types.plot(kind="bar")

plt.title("Distribution of Healthcare Facility Operators")
plt.xlabel("Operator Type")
plt.ylabel("Number of Facilities")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/04_operator_types.png")
plt.show()

# Interpretation
print("\nINTERPRETATION:")
print("Why this chart: A bar chart compares different operator categories.")

print("Pattern Observed:")
print("The chart displays the distribution of recorded healthcare operators.")

print("Conclusion:")
print("The most frequent operator category represents the largest recorded group.")


# ==========================================
# ANALYSIS 5: STATISTICAL SUMMARY
# ==========================================

print("\nStatistical Summary:")
print(df.describe(include="all"))

print("\nUnivariate Analysis Completed!")
print("Charts saved in the charts folder.")