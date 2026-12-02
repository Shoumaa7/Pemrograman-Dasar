print()
list = input().split(", ")
newItem = input()
purchasedItem = input()

list.append(newItem)

print()
if purchasedItem in list :
    list.remove(purchasedItem)
else :
    print(f"{purchasedItem} tidak ada di daftar")

print(f"Daftar belanja : {list}")
print(f"Jumlah barang : {len(list)}")
print()