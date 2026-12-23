
import pandas as pd

# Load Kaggle dataset
data = pd.read_csv("dataset/StudentPerformanceFactors.csv")

# Display first 5 records
print(data.head())

# Display dataset size
print("\nDataset Shape:")
print(data.shape)

# Display column names
print("\nColumn Names:")
print(data.columns.tolist())

# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())
