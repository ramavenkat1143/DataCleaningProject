import pandas as pd

# Load the dataset
df = pd.read_csv("raw_data.csv")
print("Original Data:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

# Remove outliers (Age > 100)
df = df[df['Age'] < 100]

# Clean text columns
df['Name'] = df['Name'].str.lower().str.strip()
df['City'] = df['City'].str.strip()

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned Data:")
print(df)
print("\n✅ Data Cleaning Completed Successfully!")
