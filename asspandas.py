
import pandas as pd

df = pd.read_csv(r"C:\Users\Hp\Desktop\egypt_House_prices(1).csv")

print(df.head())


print(df.loc[2],"\n")
print(df.loc[0:2],"\n")
#----------------------------
print(df.info(),"\n")

print(len(df),"\n")

print("Data Shape:", df.shape,"\n")

# check most repeated cities
cities = df['City'].value_counts()
print(cities.head(),"\n")

types = df['Type'].value_counts()
print(types.head(),"\n")

# convert price to number
df['Price'] = pd.to_numeric(df['Price'], errors='coerce')

# get average price
avg_price = df['Price'].mean()
print("Average price is:", avg_price)

print(df['City'].value_counts().head(),"\n")

print(df.sort_index(),"\n") # sorting the index

print(df.rename({'City': 'Location'}, axis=1),"\n")

print(df[(df.Price > 1000000) & (df.City == 'Nasr City')].head(),"\n")

print(df.describe(),"\n")


# check missing
print(df.isnull().sum())

df = df.dropna()

print(df.isnull().sum())


print("Number of duplicates:",  df.duplicated().sum())


# remove duplicates
df = df.drop_duplicates()
print("Duplicates after cleaning:", df.duplicated().sum())