# Name - Prachi Yadav
# Roll No- 2501010119



import json

# -------------------------
# Load and Save Functions
# -------------------------

def load_books():
    try:
        with open("books.json", "r") as f:
            return json.load(f)
    except:
        return []   # file not found → empty list

def save_books(books):
    with open("books.json", "w") as f:
        json.dump(books, f, indent=4)


# -------------------------
# Menu Functions
# -------------------------

def add_book(books):
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    isbn = input("Enter ISBN: ")

    book = {
        "title": title,
        "author": author,
        "isbn": isbn,
        "status": "available"
    }

    books.append(book)
    save_books(books)
    print("Book added successfully!")


def issue_book(books):
    isbn = input("Enter ISBN to issue: ")

    for book in books:
        if book["isbn"] == isbn:
            if book["status"] == "available":
                book["status"] = "issued"
                save_books(books)
                print("Book issued!")
            else:
                print("Book already issued!")
            return

    print("Book not found!")


def return_book(books):
    isbn = input("Enter ISBN to return: ")

    for book in books:
        if book["isbn"] == isbn:
            if book["status"] == "issued":
                book["status"] = "available"
                save_books(books)
                print("Book returned!")
            else:
                print("Book was not issued!")
            return

    print("Book not found!")


def view_books(books):
    if not books:
        print("No books in library!")
        return

    print("\n----- All Books -----")
    for b in books:
        print(f"{b['title']} | {b['author']} | {b['isbn']} | {b['status']}")
    print("----------------------")


def search_book(books):
    title = input("Enter title to search: ").lower()

    found = False
    for b in books:
        if title in b["title"].lower():
            print(f"{b['title']} | {b['author']} | {b['isbn']} | {b['status']}")
            found = True

    if not found:
        print("No book found!")


# -------------------------
# Main Menu
# -------------------------

books = load_books()

while True:
    print("\n===== Library Menu =====")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. View All Books")
    print("5. Search Book")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_book(books)
    elif choice == "2":
        issue_book(books)
    elif choice == "3":
        return_book(books)
    elif choice == "4":
        view_books(books)
    elif choice == "5":
        search_book(books)
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again!")