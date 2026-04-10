# Menu Driven Library System using User Defined Functions

books = {
    "python basics": 3,
    "data science": 2,
    "ai fundamentals": 1
}

members = ["M101", "M102", "M103"]

# ---------- Functions ----------

def check_membership(memberID):
    if memberID in members:
        return True
    else:
        return False

def search_book(bookName):
    if bookName.lower() in books:
        return True
    else:
        return False

def check_availability(bookName):
    if books[bookName.lower()] > 0:
        return True
    else:
        return False

def issue_book(bookName):
    books[bookName.lower()] -= 1
    print("\nBook Issued Successfully!")
    due_date = int(input("Enter due date (in days from today): "))
    return due_date

def return_book(bookName, due_date):
    return_date = int(input("Enter return date (in days from today): "))
    books[bookName.lower()] += 1

    late_days = return_date - due_date
    if late_days > 0:
        fine = late_days * 10
        print("\nBook returned late by", late_days, "days.")
        print("Fine to be paid = Rs.", fine)
    else:
        print("\nBook returned on time. No fine!")


# ---------- Main Program Loop ----------

choice = 0
due_date = 0
issued_book = ""     # To remember which book was issued

while choice != 3:
    print("\n===== LIBRARY MENU =====")
    print("1. Issue Book")
    print("2. Return Book")
    print("3. Exit")
    
    choice = int(input("Enter your choice: "))

    if choice == 1:
        memberID = input("Enter Member ID: ")

        if check_membership(memberID):
            bookName = input("Enter book name to search: ")

            if search_book(bookName):
                if check_availability(bookName):
                    issued_book = bookName
                    due_date = issue_book(bookName)
                else:
                    print("Book is currently unavailable.")
            else:
                print("Book not found in library.")
        else:
            print("Invalid membership!")

    elif choice == 2:
        if issued_book == "":
            print("No book has been issued yet.")
        else:
            return_book(issued_book, due_date)
            issued_book = ""    # reset

    elif choice == 3:
        print("Exiting the system...")

    else:
        print("Invalid option. Please try again.")

