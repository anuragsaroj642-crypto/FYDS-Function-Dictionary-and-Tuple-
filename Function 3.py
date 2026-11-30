def multiply_list(numbers):
    total = 1

    for i in numbers:
        total = total * i

    return total

numbers = [2, 3, 4, 5]
print("Multiplication:", multiply_list(numbers))
