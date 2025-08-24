import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('retail_sales_dataset.csv')

print(df)

df_sorted = df.sort_values(by="Date")
df_sorted["Transaction ID"] = range(1, len(df_sorted) + 1)
print(df_sorted)


df_sorted.drop_duplicates(inplace=True)

df_sorted["Date"] = pd.to_datetime(df_sorted["Date"])

df_sorted["Months"] = df_sorted["Date"].dt.to_period("M")

month_sales = df_sorted.groupby("Months")["Total Amount"].sum()

print(df_sorted)
print(month_sales)

df_encoded = pd.get_dummies(df_sorted, columns=["Product Category"])

# converting boolean calue of months_ into binary 0, 1
df_encoded[df_encoded.filter(like="Product Category_").columns] = (
    df_encoded.filter(like="Product Category_").astype(int)
)
print(df_encoded)


x_axis = month_sales.index.astype(str)
y_axis = month_sales.values
plt.figure(figsize=(10,5))
plt.bar(x_axis, y_axis, color="red")
plt.title("Monthly Sales Insight")
plt.xlabel("Months")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.show()

category_sales = df_sorted.groupby("Product Category")["Total Amount"].sum()

plt.pie(category_sales, autopct="%1.1f%%", shadow=True, labels=category_sales.index, startangle=90)

plt.show()

