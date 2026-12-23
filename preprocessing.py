
import pandas as pd
print("Preprocessing program started!")
# Load dataset
data = pd.read_csv("dataset/StudentPerformanceFactors.csv")

# Display missing values before cleaning
print("Missing Values Before Cleaning:")
print(data.isnull().sum())

# Fill missing numerical values with median
for column in data.select_dtypes(include="number").columns:
    data[column] = data[column].fillna(data[column].median())

# Fill missing categorical values with mode
for column in data.select_dtypes(include="object").columns:
    data[column] = data[column].fillna(data[column].mode()[0])

# Remove duplicate records
data = data.drop_duplicates()

# Display missing values after cleaning
print("\nMissing Values After Cleaning:")
print(data.isnull().sum())

# Save cleaned dataset
data.to_csv("dataset/cleaned_student_data.csv", index=False)

print("\nData cleaning completed successfully!")
print("Cleaned dataset saved.")
print("Preprocessing program finished!")