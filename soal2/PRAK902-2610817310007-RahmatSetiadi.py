values = list(map(int, input().split()))
values.sort()

print(f"Nilai urut: {values}")
print(f"Tertinggi: {max(values)}")
print(f"Terendah: {min(values)}")

average = float(sum(values)) / len(values)
print(f"Rata-rata: {average:.2f}")
