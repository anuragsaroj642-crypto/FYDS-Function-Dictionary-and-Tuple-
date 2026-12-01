my_dict = {3: "Apple", 1: "Mango", 2: "Banana"}

new_dict = {}

for i in sorted(my_dict):
    new_dict[i] = my_dict[i]

print("Original Dictionary:", my_dict)
print("Sorted Dictionary:", new_dict)
