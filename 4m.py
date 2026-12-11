def filter_long_names(names: list[str]) -> list[str]:
    result = []

    for x in names:
        if len(x) >= 5:
            result.append(x)

    return result


print(filter_long_names(["Ali", "Olim", "Murod"]))
print(filter_long_names(["Shoxrux", "Javlon", "Elyor"]))