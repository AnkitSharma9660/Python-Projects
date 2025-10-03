# Library Management System

class Library:
    def __init__(self):
        self.books = []

    def menu(self):
        while True:
            print("\nLibrary Management System")
            print("1. Add Book")
            print("2. Search Book")
            print("3. Remove Book")
            print("4. Display All Books")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.add_book()
            elif choice == '2':
                self.search_book()
            elif choice == '3':
                self.remove_book()
            elif choice == '4':
                self.display_all_books()
            elif choice == '5':
                print("Exiting Library Management System. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

    def add_book(self):
        book_name = input("Enter the book name: ")
        author_name = input("Enter the author name: ")
        self.books.append({"book_name": book_name, "author_name": author_name})
        print("Book added successfully!")

    def search_book(self):
        search_term = input("Enter the book name or author name to search: ")
        found_books = [book for book in self.books if search_term.lower() in book["book_name"].lower() or search_term.lower() in book["author_name"].lower()]
        if found_books:
            print("\nSearch Results:")
            for book in found_books:
                print(f"Book Name: {book['book_name']}, Author: {book['author_name']}")
        else:
            print("No books found matching your search term.")

    def remove_book(self):
        remove_term = input("Enter the book name or author name to remove: ")
        initial_book_count = len(self.books)
        self.books = [book for book in self.books if remove_term.lower() not in book["book_name"].lower() and remove_term.lower() not in book["author_name"].lower()]
        if len(self.books) < initial_book_count:
            print("Book(s) removed successfully!")
        else:
            print("No books found matching your remove term.")


    def display_all_books(self):
        if self.books:
            print(f"\nTotal books: {len(self.books)}")
            for index, book in enumerate(self.books):
                print(f"Book({index + 1})")
                print(f"Book name: {book['book_name']}")
                print(f"Author: {book['author_name']}")
        else:
            print("The library is empty.")

# Create an instance of the Library class and run the menu
library = Library()
library.menu()