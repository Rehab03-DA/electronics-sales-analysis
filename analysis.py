
import pandas as pd
import matplotlib.pyplot as plt

# Load Excel file
df = pd.read_excel("xlsx(1).xlsx")

# Display first rows
print("Sales Data:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Statistical analysis
print("\nSales Statistics:")
print(df.describe())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Save a chart
df.select_dtypes(include="number").sum().plot(
    kind="bar",
    title="Electronics Sales Analysis"
)

plt.tight_layout()
plt.savefig("sales_analysis.png")
