N = int(input())
stock = []

for i in range(N):
    item_data = input().split()
    item_tuple = (item_data[0], int(item_data[1]))
    stock.append(item_tuple)

search_item = input()
for item in stock:
    print(f"{item[0]} : {item[1]}")
for item in stock:
    if item[0] == search_item:
        print(f"Stok {search_item} saat ini : {item[1]}")
        break
else:
    print(f"Barang {search_item} tidak ada di gudang")
