anagram = lambda a, b: sorted(a) == sorted(b)

soz1 = input()
soz2 = input()

print(anagram(soz1, soz2))