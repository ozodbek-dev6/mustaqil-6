def get_negative_numbers(numbers: list[int]) -> list[int]:
    result = []

    for x in numbers:
        if x < 0:
            result.append(x)

    return result


print(get_negative_numbers([3, -1, 5, -7]))
print(get_negative_numbers([-10, 5, 9, -3]))