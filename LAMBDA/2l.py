ortacha = lambda sonlar: sum(sonlar) / len(sonlar)

sonlar = input("soni kiriting: ")
sonlar = tuple(map(int, sonlar.strip("()").split(",")))

print(ortacha(sonlar))