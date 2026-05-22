from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import re

# Setup Driver
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

all_data = []

# Total Pages
pages = 10

for page in range(1, pages + 1):

    print(f"\nScraping Page {page}...")

    url = f"https://www.flipkart.com/search?q=smartphones&page={page}"

    driver.get(url)

    time.sleep(5)

    # Directly find all data separately
    names = driver.find_elements(By.CLASS_NAME, "RG5Slk")

    prices = driver.find_elements(By.CLASS_NAME, "hZ3P6w")

    ratings = driver.find_elements(By.CLASS_NAME, "MKiFS6")

    specs = driver.find_elements(By.CLASS_NAME, "DTBslk")

    print("Names Found:", len(names))
    print("Prices Found:", len(prices))

    # Skip if empty
    if len(names) == 0:
        continue

    for i in range(len(names)):

        try:
            name = names[i].text
            price = prices[i].text

            # Rating
            try:
                rating = ratings[i].text.split("\n")[0]
            except:
                rating = None

            # Specifications handling
            ram = ""
            storage = ""
            battery = ""

            
            # 4 specs per product
            start = i * 4
            end = start + 4

            product_specs = specs[start:end]

            for spec in product_specs:

                text = spec.text

                # RAM & Storage
                if "RAM" in text and "ROM" in text:

                    ram_match = re.search(
                        r'(\d+\s*GB)\s*RAM',
                        text
                    )

                    storage_match = re.search(
                        r'(\d+\s*GB)\s*ROM',
                        text
                    )

                    if ram_match:
                        ram = ram_match.group(1)

                    if storage_match:
                        storage = storage_match.group(1)

                # Battery
                if "mAh" in text:
                    battery = text

            # Store Data
            all_data.append({
                "Name": name,
                "Brand": name.split()[0],
                "Price": price,
                "Rating": rating,
                "RAM": ram,
                "Storage": storage,
                "Battery": battery
            })

        except Exception as e:
            print("Error:", e)

# Close Browser
driver.quit()

# Check data
if len(all_data) == 0:
    print("No data scraped!")
    exit()

# Create DataFrame
df = pd.DataFrame(all_data)

# Clean Price
df["Price"] = (
    df["Price"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Clean Rating
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

# Remove duplicates
df.drop_duplicates(inplace=True)

# Reset Index
df.reset_index(drop=True, inplace=True)

# Save CSV
df.to_csv("Data/flipkart_smartphonesss.csv", index=False)

# Output
print("\nTotal Products Scraped:", len(df))

print("\nFirst 5 Rows:")
print(df.head())

print("\nCSV Saved Successfully!")