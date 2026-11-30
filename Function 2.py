def sum_list(numbers):
    total = 0

    for i in numbers:
        total = total + i

    return total

numbers = [1, 2, 3, 4, 5]
print("Sum:", sum_list(numbers))
