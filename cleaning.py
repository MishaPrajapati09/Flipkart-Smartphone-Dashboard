import pandas as pd

# load dataset 
df = pd.read_csv("Data/flipkart_smartphonesss.csv")

#remove missing values
df.dropna(inplace=True)

#remove duplicates
df.drop_duplicates(inplace=True)

#convert ram to numeric
df["RAM_GB"] = (
    df["RAM"]
    .str.replace("GB","",regex=False)
    .astype(int)
)
#convert storage to numeric
df["storage_GB"] = (
    df["Storage"]
    .str.replace("GB","",regex=False)
    .astype(int)
)

#extract battery numeric
df["Battery_mAh"]=(
    df["Battery"]
    .str.extract(r'(\d+)')
    .astype(int)
)

#save clean data
df.to_csv("cleaned_flipkart_dataaa.csv",index=False)
print(df.head())
print("\n saved data successfully!")



