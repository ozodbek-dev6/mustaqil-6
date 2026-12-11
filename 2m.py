def extract_even_numbers(numbers: list[int]) -> list[int]:
    result = []

    for x in numbers:
        if x % 2 == 0:
            result.append(x)

    return result


print(extract_even_numbers([1, 2, 3, 4, 5, 6]))
print(extract_even_numbers([7, 9, 12, 18]))