N = int(input())
cities = []

for i in range(N):
    city_data = input().split()
    city_tuple = (city_data[0], float(city_data[1]), float(city_data[2]))
    cities.append(city_tuple)

for city in cities:
    print(f"{city[0]}: lintang {city[1]},bujur {city[2]}")
print(f"Tujuan pertama : {cities[0]}")
