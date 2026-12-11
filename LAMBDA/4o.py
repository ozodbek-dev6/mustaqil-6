fanlar = []

n = int(input())

for i in range(n):
    fan = input()
    ball = int(input())
    fanlar.append((fan, ball))

natija = sorted(fanlar, key=lambda x: x[1])

print(natija)