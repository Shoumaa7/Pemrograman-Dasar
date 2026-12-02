print()
n = int(input())
stock = {}

for i in range(n):
    item, amount = input().split()
    stock[item] = int(amount)
searchItem = input()

print()
for item in stock:
    print(f"{item} : {stock[item]}")

if stock.get(searchItem) is None:
    print(f"Barang {searchItem} tidak ada di gudang")
else:
    print(f"Stok {searchItem} saat ini : {stock[searchItem]}")
print()