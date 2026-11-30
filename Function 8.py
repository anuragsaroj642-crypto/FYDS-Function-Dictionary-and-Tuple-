def distinct_list(numbers):
    new_list = []

    for i in numbers:
        if i not in new_list:
            new_list.append(i)

    return new_list

numbers = [1, 2, 2, 3, 3, 4, 5]
print("Distinct elements:", distinct_list(numbers))
