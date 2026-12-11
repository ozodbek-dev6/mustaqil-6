kesishma = lambda a, b: [i for i in a if i in b]

a = input().split(",")
b = input().split(",")

a = [int(i) for i in a]
b = [int(i) for i in b]

print(kesishma(a, b))