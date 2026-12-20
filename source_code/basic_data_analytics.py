import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r'C:\Users\kahki\projects\Employee-Analytics\input\retail_sales_2026.csv')
print(df.head())
category_profit = df.groupby('category')['profit'].sum().sort_values(ascending=False)
colors = ["#008080"] + ["#cccccc"] * (len(category_profit) - 1)

# Create a horizontal bar chart leaderboard (top to bottom)
plt.barh(
    category_profit.index,
    category_profit.values,
    color=colors,
    edgecolor="black",
)
plt.xlabel("Total Profit ($)")
plt.ylabel("Category")
plt.title("Electronics Tops The Profit ($)")

# Remove top and right spines
ax = plt.gca()
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Invert y-axis to ensure the highest profit is at the top
ax.invert_yaxis()

plt.savefig("output/leaderboard_plot.png", bbox_inches="tight")
plt.close()