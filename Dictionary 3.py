my_dict = {
    "name": "Anushree",
    "age": 19,
    "city": "Mumbai"
}

my_dict.pop("age")

print("Dictionary:", my_dict)

print("All key-value pairs:")

for key, value in my_dict.items():
    print(key, ":", value)

if "name" in my_dict:
    print("Key exists")
else:
    print("Key does not exist")
