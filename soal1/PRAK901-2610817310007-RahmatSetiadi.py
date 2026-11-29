shopping_list = input().split(", ")
new_item = input()
removed_item = input()

shopping_list.append(new_item)
if removed_item in shopping_list:
    shopping_list.remove(removed_item)
else:
    print(f"{removed_item} tidak ada di daftar.")

print(f"Daftar belanja: {shopping_list}")
print(f"Jumlah barang: {len(shopping_list)}")
