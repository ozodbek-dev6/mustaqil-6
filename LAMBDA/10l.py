teskari = lambda x: x[::-1]

sonlar = input().split(",")
sonlar = [int(i) for i in sonlar]

print(teskari(sonlar))