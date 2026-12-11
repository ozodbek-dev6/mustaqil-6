def multiply_by_index(numbers: list[int]) -> list[int]:
    result = []

    for i in range(len(numbers)):
        result.append(numbers[i] * i)

    return result


print(multiply_by_index([1, 2, 3, 4]))
print(multiply_by_index([5, 10, 15]))