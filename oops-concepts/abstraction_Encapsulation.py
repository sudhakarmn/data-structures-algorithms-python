class library:
    def __init__(self, list_books):
        self.available_books = list_books

    def book_availability(self):
        for book in self.available_books:
            print("Available Books are ",book)

    def lend_books(self, book):
        if book in self.available_books:
            self.available_books.remove(book)
            print("you have collected book",book)
        else:
            print(book,"is not available")
        
    def add_books(self, book):
        self.available_books.append(book)
        print("you have returned you book")

class customer:
    def request_book(self):
        print("Enter the book name to borrow")
        self.book = input()
        return self.book

    def return_book(self):
        print("Enter the book name to return")
        self.book = input()
        return self.book

object_library = library(['A','B','C','D'])
object_customer = customer()
while True:
    print("Enter 1 to display books availability")
    print("Eneter 2 to request a book")
    print("Enter 3 to return the book")
    print("Enter 4 for exit")

    user_choice = int(input())

    if user_choice == 1:
        object_library.book_availability()
    elif user_choice == 2:
        requested_book = object_customer.request_book()
        object_library.lend_books(requested_book)
    elif user_choice == 3:
        returned_book = object_customer.return_book()
        object_library.add_books(returned_book)
    elif user_choice == 4:
        quit()
