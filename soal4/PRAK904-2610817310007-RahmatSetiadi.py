N = int(input())
stock = {}
for i in range(N):
    item_data = input().split()
    stock[item_data[0]] = int(item_data[1])

search_item = input()
for item in stock:
    print(f"{item} : {stock[item]}")
if search_item in stock:
    print(f"Stok {search_item} saat ini : {stock[search_item]}")
else:
    print(f"Barang {search_item} tidak ada di gudang")
