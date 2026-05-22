import pandas as pd

#load cleaned dataset
df = pd.read_csv("Data/cleaned_flipkart_dataaa.csv")

#basic infor
print("\nDataset info")
print(df.info())

#frist 5 rows
print("\nFirst 5 rows")
print(df.head())

#statistical summary
print("\nstatistical summary")
print(df.describe())

#Average price
print("Average price")
print(df['Price'].mean())

#Highest price Phone
print("\nHighest price of phone")
print(df.loc[df["Price"].idxmax()])

#Lowest price
print("\nLowest price")
print(df.loc[df["Price"].idxmin()])

#Average rating
print("\n Average ratings")
print(df["Rating"].mean())

#Brand wise avg price
print("\nBrand wise Avg Price")
print(
    df.groupby("Brand")["Price"]
    .mean()
    .sort_values(ascending=False)
)

#Most common RAM
print("\nMost Common RAM")
print(df["RAM_GB"].value_counts())

#Most common storage
print("\nMost common storage")
print(df["Storage"].value_counts())

#Top Rated phone
print("\nTop rated phones")
print(
    df.sort_values(by="Rating",ascending=False)
    [["Name","Rating","Price"]]
    .head(10)
    )