books = []  # means list
print("Add")
print("Remove")
print("Search")
print("Exit")
command = input("Enter your command: ")
while True:

    if command == "Add":
        book = input("Enter book name: ")
        books.append(book)
        print("Book is added")

    elif command == "Remove":
        book = input("Enter book name that you want to remove: ")

        if book in books:
            books.remove(book)
            print("Book removed")
        else:
            print("Book not found")

    elif command == "Search":
        book = input("Enter book name to search: ")

        if book in books:
            print("Book found")
        else:
            print("Book not found!")

    elif command == "Exit":
        print("Exit system")
        break

    else:
        print("Invalid input")
