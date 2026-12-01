global_var = 10

def change_value():
    global global_var
    global_var = 20

change_value()

print("Global variable:", global_var)
