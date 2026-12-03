import requests

all_price = []
url = "https://catalog.onliner.by/sdapi/catalog.api/search/dram?group=0&group_limit=0&page=2"
data = requests.get(url).json()
all_price = [data]
if "amount" in all_price:
    idx = all_price.index("amount")
    print(f"{all_price[idx]}")


print(all_price)
