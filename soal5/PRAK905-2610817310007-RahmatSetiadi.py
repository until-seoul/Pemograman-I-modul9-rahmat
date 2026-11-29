N = int(input())
stock = {}

for i in range(N):
    item_data = input().split()
    stock[item_data[0]] = int(item_data[1])

M = int(input())
for i in range(M):
    sale_data = input().split()
    sale_item = sale_data[0]
    sale_quantity = int(sale_data[1])

    if sale_item in stock:
        if stock[sale_item] >= sale_quantity:
            stock[sale_item] -= sale_quantity
            print(f"Terjual {sale_item} {sale_quantity}, sisa {stock[sale_item]}")
        else:
            print(f"Stok {sale_item} tidak cukup")
    else:
        print(f"Barang {sale_item} tidak ada")
print(f"Stok akhir : {stock}")
