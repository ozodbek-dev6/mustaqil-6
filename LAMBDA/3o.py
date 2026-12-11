kabisa = lambda yil: yil % 400 == 0 or (yil % 4 == 0 and yil % 100 != 0)

yil = int(input())
print(kabisa(yil))