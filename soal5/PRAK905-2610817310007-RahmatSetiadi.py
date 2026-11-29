N = int(input())
stock = []

for i in range(N):
    item_data = input().split()
    item_tuple = (item_data[0], int(item_data[1]))
    stock.append(item_tuple)

M = int(input())
for i in range(M):
    sale_data = input().split()
    sale_item = sale_data[0]
    sale_quantity = int(sale_data[1])

    for j in range(len(stock)):
        if stock[j][0] == sale_item:
            if stock[j][1] >= sale_quantity:
                stock[j] = (stock[j][0], stock[j][1] - sale_quantity)
                print(f"Terjual {sale_item} {sale_quantity}, sisa {stock[j][1]}.")
            else:
                print(f"Stok {sale_item} tidak cukup.")
            break
    else:
        print(f"Barang {sale_item} tidak ada di gudang.")

stock_dict = dict(stock)
print(f"Stok Akhir: {stock_dict}")
