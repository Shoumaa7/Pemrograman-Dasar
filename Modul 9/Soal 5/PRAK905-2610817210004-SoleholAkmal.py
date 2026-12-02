print()
n = int(input())
stock = {}

for i in range(n):
    item, amount = input().split()
    stock[item] = int(amount)

m = int(input())
transactions = []
for i in range(m):
    item, sold = input().split()
    transactions.append((item, int(sold)))

print()
for item, sold in transactions:
    if item not in stock:
        print(f"Barang {item} tidak ada")
    elif stock[item] < sold:
        print(f"Stok {item} tidak cukup")
    else:
        stock[item] = stock[item] - sold
        print(f"Terjual {item} {sold}, sisa {stock[item]}")

print("Stok akhir :", stock)
print()