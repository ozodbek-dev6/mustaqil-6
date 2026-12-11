sonlar = []

n = int(input("sonini kiriting: "))

for i in range(n):
    a, b = map(int, input().split(","))
    sonlar.append((a, b))

natija = sorted(sonlar, key=lambda x: x[1])

print(natija)