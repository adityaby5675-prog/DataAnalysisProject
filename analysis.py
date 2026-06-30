import pandas as pd

# Read the CSV file
df = pd.read_csv("students.csv")

print("----- Student Data -----")
print(df)

# Calculate average marks
df["Average"] = (df["Math"] + df["Science"] + df["English"]) / 3

print("\n----- Average Marks -----")
print(df[["Name", "Average"]])

# Find the topper
topper = df.loc[df["Average"].idxmax()]

print("\n----- Topper -----")
print("Name:", topper["Name"])
print("Average:", round(topper["Average"], 2))

# Subject averages
print("\n----- Subject Averages -----")
print("Math:", df["Math"].mean())
print("Science:", df["Science"].mean())
print("English:", df["English"].mean())