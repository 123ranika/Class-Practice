name = input("Enter your first and last name: ")

space = name.find(" ")

first_name = name[slice(0, space)]
last_name = name[slice(space + 1,)]

first_name = first_name.capitalize()
last_name = last_name.capitalize()

print("Hi", first_name, last_name)
