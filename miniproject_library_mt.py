# simple library management:
#---------------------------------

# Library data stored using nested dictionary
# library -> dictionary ,key= book_id, value = book details(inner dictionary)

library = {
    1: {"title": "Python Basics", "author": "John Doe", "copies": 3},
    2: {"title": "Data Science", "author": "Jane Smith", "copies": 2},
    3: {"title": "AI & ML", "author": "Alan Turing", "copies": 1},
}

def display_books():
    print(" Available Books:")
    
    print("{:<5} {:<20} {:<15} {:<7}".format("ID", "Title", "Author", "Copies")) # left aligning text

    for book_id, info in library.items(): # return tuple as key-value pairs
                                          # book_id -> key info -> value(contains book details as inner dictionary)

        print("{:<5} {:<20} {:<15} {:<7}".format(book_id, info["title"], info["author"], info["copies"]))

# .......Adding a new book to the library.......

def add_book():

#Adds 1 to the max key to generate the next book ID.
# Checks if the library dictionary is not empty.
#If it’s empty (no books yet), the first book_id should be 1.


    book_id = max(library.keys()) + 1 if library else 1 

    title = input("Enter book title: ")
    author = input("Enter author name: ")
    copies = int(input("Enter number of copies: "))

# new book adding to the  dictionary - library

    library[book_id] = {"title": title, "author": author, "copies": copies}

    print(" Book added successfully!.....")

#......issuing a book to the user........


def issue_book():

    book_id = int(input("Enter Book ID to issue: "))

    if book_id in library and library[book_id]["copies"] > 0:

        library[book_id]["copies"] -= 1 # decrement the no of copies

        print(f" {library[book_id]['title']} issued successfully!")
    else:
        print(" Book not available!")

# ......returning a book to the library..........


def return_book():

    book_id = int(input("Enter Book ID to return: "))

    if book_id in library:

        library[book_id]["copies"] += 1 # increment the no of copies

        print(f"{library[book_id]['title']} returned successfully!")
    else:

        print(" Invalid Book ID!")


# Main Menu
while True:
    print("\n===== Library Menu =====")
    print("1. Display Books")
    print("2. Add Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        display_books()
    elif choice == "2":
        add_book()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        print(" Exiting... Goodbye!")
        break
    else:
        print(" Invalid choice! Try again.")
