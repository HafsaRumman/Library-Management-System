class Book:
    def __init__(self, title, author, is_available=True):
        self.title = title
        self.author = author
        self.is_available = is_available
        
    def __str__(self):
        status = "Available" if self.is_available else "Borrowed"
        return f'"{self.title}" by {self.author} ({status})'
    
class Library:
    def __init__(self):
        self.books = []
        print("Welcome to the Simple Management System!")
        
    def add_book(self, title, author):
        new_book = Book(title, author)
        self.books.append(new_book)
        print(f'Book "{title}" has been added.')
        
    #def remove_book(self, title, author):
        #removed_book = Book(title, author)
        #self.books.remove(removed_book)
        #print(f'Book "{title}" has been removed.')
        
    def remove_book(self, title, author):
        found_book = None
        for book in self.books:
            if book.title.lower() == title.lower() and book.author.lower() == author.lower():
                found_book = book
                break
        
        if found_book:
            self.books.remove(found_book)
            print(f'Book "{title}" by {author} has been removed.')
        else:
            print(f'Book "{title}" by {author} was not found.')
        
    def display_books(self):
        if not self.books:
            print("the library is Currently empty.")
            return
        print("\nCurrent library Books.")
        for book in self.books:
            print(f'- {book}')
            
    def borrow_book(self,title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_available:
                    book.is_available = False
                    print(f'You have borrowed "{book.title}".')
                    return
                else:
                    print(f'Sorry, "{book.title}" is currently unavailable.')
                    return
        print(f'Book "{title}" was not found.')
        
    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_available:
                    book.is_available = True
                    print(f'Thank you for returning "{book.title}".')
                    return
                else:
                    print(f'"{book.title}" was not borrowed.')
                    return
        print(f'Book "{title}" was not found.')
        
def main():
    library = Library()
    
    while True:
        print("\nMain Menu: ")
        print("1. Display all books.")
        print("2. Add a new book.")
        print("3. Remove an old book.")
        print("4. Borrow a book.")
        print("5. Return a book.")
        print("6. Exit.")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == "1":
            library.display_books()
            
        elif choice == "2":
            title = input("Enter the name of the book: ")
            author = input("Enter the name of the author: ")
            library.add_book(title, author)
            
        elif choice == "3":
            title = input("Enter the name of the book: ")
            author = input("Enter the name of the author: ")
            library.remove_book(title, author)
            
        elif choice == "4":
            title = input("Enter the name of the book you want to borrow: ")
            library.borrow_book(title)
            
        elif choice == "5":
            title = input("Enter the name of the book you are returning: ")
            library.return_book(title)
        
        elif choice == "6":
            print("Thank you for using the Simple Library System. Goodbye! ")
            break
        
        
if __name__ == "__main__":
    main()