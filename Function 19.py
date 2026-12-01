def largest(numbers):
    big = numbers[0]

    for i in numbers:
        if i > big:
            big = i

    return big

numbers = [10, 50, 20, 80, 30]
print("Largest number:", largest(numbers))
