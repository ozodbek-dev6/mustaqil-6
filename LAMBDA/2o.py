raqamlar = lambda x: "".join(i for i in x if i.isdigit())

soz = input()
print(raqamlar(soz))