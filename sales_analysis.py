import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file
df = pd.read_excel("sales_data.xlsx")

# Total Sales
print("Total Sales:", df["Sales"].sum())

# Sales by Month
monthly_sales = df.groupby("Month")["Sales"].sum()

# Create chart
plt.figure(figsize=(8,5))
monthly_sales.plot(kind="bar")
plt.title("Monthly Sales")
plt.ylabel("Sales")
plt.tight_layout()

# Save chart
plt.savefig("monthly_sales.png")

print("Chart saved as monthly_sales.png")
plt.show()