sana = lambda x: {
    "yil": int(x.split("-")[0]),
    "oy": int(x.split("-")[1]),
    "kun": int(x.split("-")[2])
}

kun = input()
print(sana(kun))