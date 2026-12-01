def even_numbers():
    numbers = []

    for i in range(100, 151):
        if i % 2 == 0:
            numbers.append(i)

    return numbers

print(even_numbers())
