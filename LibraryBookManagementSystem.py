class BookNode:
    def __init__(self, book_id, title, author, status="Available"):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.status = status
        self.next = None


class BookList:
    def __init__(self):
        self.head = None

    def insertBook(self, book_id, title, author):
        new_book = BookNode(book_id, title, author)
        if self.head == None:
            self.head = new_book
        else:
            temp = self.head
            while temp.next != None:
                temp = temp.next
            temp.next = new_book
        print("Book added successfully.\n")

    def deleteBook(self, book_id):
        temp = self.head
        prev = None
        while temp != None:
            if temp.book_id == book_id:
                if prev == None:
                    self.head = temp.next
                else:
                    prev.next = temp.next
                print("Book deleted successfully.\n")
                return
            prev = temp
            temp = temp.next
        print("Book not found.\n")

    def searchBook(self, book_id):
        temp = self.head
        while temp != None:
            if temp.book_id == book_id:
                print("\nBook Found:")
                print("ID:", temp.book_id)
                print("Title:", temp.title)
                print("Author:", temp.author)
                print("Status:", temp.status, "\n")
                return temp
            temp = temp.next
        print("Book not found.\n")
        return None

    def displayBooks(self):
        if self.head == None:
            print("No books available in the library.\n")
            return
        temp = self.head
        print("\nCurrent Library Books:")
        while temp != None:
            print("ID:", temp.book_id, "| Title:", temp.title, "| Author:", temp.author, "| Status:", temp.status)
            temp = temp.next
        print()


class TransactionStack:
    def __init__(self):
        self.stack = []

    def push(self, action):
        self.stack.append(action)

    def pop(self):
        if len(self.stack) == 0:
            return None
        return self.stack.pop()

    def viewTransactions(self):
        if len(self.stack) == 0:
            print("No transactions yet.\n")
            return
        print("\nRecent Transactions:")
        for t in reversed(self.stack):
            print(t['action'].capitalize(), "- BookID:", t['book_id'])
        print()


class LibrarySystem:
    def __init__(self):
        self.books = BookList()
        self.transactions = TransactionStack()

    def issueBook(self, book_id):
        book = self.books.searchBook(book_id)
        if book != None:
            if book.status == "Issued":
                print("Book already issued.\n")
            else:
                book.status = "Issued"
                self.transactions.push({"action": "issue", "book_id": book_id})
                print("Book issued successfully.\n")

    def returnBook(self, book_id):
        book = self.books.searchBook(book_id)
        if book != None:
            if book.status == "Available":
                print("Book is not currently issued.\n")
            else:
                book.status = "Available"
                self.transactions.push({"action": "return", "book_id": book_id})
                print("Book returned successfully.\n")

    def undoTransaction(self):
        last_action = self.transactions.pop()
        if last_action == None:
            print("No transactions to undo.\n")
            return
        book = self.books.searchBook(last_action["book_id"])
        if book == None:
            print("Book record not found.\n")
            return
        if last_action["action"] == "issue":
            book.status = "Available"
            print("Undo successful: Book is now Available again.\n")
        elif last_action["action"] == "return":
            book.status = "Issued"
            print("Undo successful: Book is now Issued again.\n")

    def viewTransactions(self):
        self.transactions.viewTransactions()


def main():
    system = LibrarySystem()

    while True:
        print("===== Library Book Management System =====")
        print("1. Insert Book")
        print("2. Delete Book")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Undo Last Transaction")
        print("7. View Transactions")
        print("8. Display All Books")
        print("9. Exit")
        print("==========================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_id = int(input("Enter Book ID: "))
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            system.books.insertBook(book_id, title, author)

        elif choice == "2":
            book_id = int(input("Enter Book ID to delete: "))
            system.books.deleteBook(book_id)

        elif choice == "3":
            book_id = int(input("Enter Book ID to search: "))
            system.books.searchBook(book_id)

        elif choice == "4":
            book_id = int(input("Enter Book ID to issue: "))
            system.issueBook(book_id)

        elif choice == "5":
            book_id = int(input("Enter Book ID to return: "))
            system.returnBook(book_id)

        elif choice == "6":
            system.undoTransaction()

        elif choice == "7":
            system.viewTransactions()

        elif choice == "8":
            system.books.displayBooks()

        elif choice == "9":
            print("Exiting the system.")
            break

        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()
