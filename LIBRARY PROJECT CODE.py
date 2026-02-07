from collections import deque
import os

DATA_FILE = "library_data.txt"

books = {}
book_list = []
request_queue = deque()


# -------------------------------
# Load Data from File
# -------------------------------
def load_data():
    if not os.path.exists(DATA_FILE):
        return

    with open(DATA_FILE, "r") as file:
        for line in file:
            data = line.strip().split(",")
            book_id = int(data[0])
            books[book_id] = {
                "title": data[1],
                "author": data[2],
                "quantity": int(data[3]),
                "borrowed": data[4] == "True"
            }
            book_list.append(book_id)
    book_list.sort()


# -------------------------------
# Save Data to File
# -------------------------------
def save_data():
    with open(DATA_FILE, "w") as file:
        for book_id, details in books.items():
            file.write(f"{book_id},{details['title']},{details['author']},"
                       f"{details['quantity']},{details['borrowed']}\n")


# -------------------------------
# Add Book
# -------------------------------
def add_book():
    try:
        book_id = int(input("Enter Book ID: "))
        if book_id in books:
            print("Book already exists.")
            return

        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        quantity = int(input("Enter Quantity: "))

        books[book_id] = {
            "title": title,
            "author": author,
            "quantity": quantity,
            "borrowed": False
        }

        book_list.append(book_id)
        book_list.sort()
        save_data()
        print("Book added successfully.")

    except ValueError:
        print("Invalid input. Please enter correct values.")


# -------------------------------
# Binary Search
# -------------------------------
def binary_search(book_id):
    low, high = 0, len(book_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if book_list[mid] == book_id:
            return True
        elif book_list[mid] < book_id:
            low = mid + 1
        else:
            high = mid - 1
    return False


# -------------------------------
# Search Book
# -------------------------------
def search_book():
    try:
        book_id = int(input("Enter Book ID to search: "))
        if binary_search(book_id):
            book = books[book_id]
            print("\nBook Found")
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Quantity:", book["quantity"])
            print("Borrowed:", book["borrowed"])
        else:
            print("Book not found.")
    except ValueError:
        print("Invalid Book ID.")


# -------------------------------
# Update Book
# -------------------------------
def update_book():
    try:
        book_id = int(input("Enter Book ID to update: "))
        if book_id in books:
            books[book_id]["title"] = input("New Title: ")
            books[book_id]["author"] = input("New Author: ")
            books[book_id]["quantity"] = int(input("New Quantity: "))
            save_data()
            print("Book updated successfully.")
        else:
            print("Book not found.")
    except ValueError:
        print("Invalid input.")


# -------------------------------
# Delete Book
# -------------------------------
def delete_book():
    try:
        book_id = int(input("Enter Book ID to delete: "))
        if book_id in books:
            del books[book_id]
            book_list.remove(book_id)
            save_data()
            print("Book deleted successfully.")
        else:
            print("Book not found.")
    except ValueError:
        print("Invalid Book ID.")


# -------------------------------
# Borrow Book
# -------------------------------
def borrow_book():
    try:
        book_id = int(input("Enter Book ID to borrow: "))
        if book_id in books:
            if books[book_id]["quantity"] > 0:
                books[book_id]["quantity"] -= 1
                books[book_id]["borrowed"] = True
                save_data()
                print("Book borrowed successfully.")
            else:
                request_queue.append(book_id)
                print("Book unavailable. Added to request queue.")
        else:
            print("Book not found.")
    except ValueError:
        print("Invalid input.")


# -------------------------------
# Return Book
# -------------------------------
def return_book():
    try:
        book_id = int(input("Enter Book ID to return: "))
        if book_id in books:
            books[book_id]["quantity"] += 1
            books[book_id]["borrowed"] = False
            save_data()
            print("Book returned successfully.")
        else:
            print("Book not found.")
    except ValueError:
        print("Invalid input.")


# -------------------------------
# Display Books
# -------------------------------
def display_books():
    if not books:
        print("No books available.")
        return

    for book_id, details in books.items():
        print("\nBook ID:", book_id)
        print("Title:", details["title"])
        print("Author:", details["author"])
        print("Quantity:", details["quantity"])
        print("Borrowed:", details["borrowed"])


# -------------------------------
# Main Menu
# -------------------------------
def main_menu():
    load_data()
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Update Book")
        print("4. Delete Book")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Display All Books")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            search_book()
        elif choice == "3":
            update_book()
        elif choice == "4":
            delete_book()
        elif choice == "5":
            borrow_book()
        elif choice == "6":
            return_book()
        elif choice == "7":
            display_books()
        elif choice == "8":
            print("Thank you for using Library Management System.")
            break
        else:
            print("Invalid choice. Try again.")


# Run Program
main_menu()