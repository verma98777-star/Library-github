Books = []
issued_books=[]
def add_books():
    name = input('enter book name: ')
    Books.append(name)
    print(name, 'issued')
def show_books():
    if len(Books) == 0:
        print('no books available')
    else:
        print('available books : ')
        for book in Books:
            print(book)
def issue_books():
    if len(Books) == 0:
        print('no books available')
    name = input('enter book name: ')
    student_name = input('enter student name: ')
    days = int(input('enter number of days you want to issue book: '))
    if name in Books:
        Books.remove(name)
        issued_books.append((name, student_name, days))
        print(name, 'issued')
    else:
        print(name, 'not available')  
    if name in issued_books:
        print(name, 'books are not returned in time you will be fined')
        print('if you are not return book first week you will be fined 10 rs ')
        print('if you are not return book second week you will be fined 20 rs ')
        print('if you are not return book third week you will be fined 30 rs   ') 
def calculate_fine(days):
    name = input('enter books name: ')
    fine = 0
    if name in issued_books:
        if days <= 7:
            fine = 10
        elif days <= 14:
            fine = 20 
        elif days <= 21:
            fine = 30
    return fine


def return_books():
    name = input('enter book name you want to return: ')
    if name in issued_books:
        days = issued_books[name]['days']
        if days > 7:
            fine = calculate_fine(days)
            print('you have to pay fine of', fine, 'rs')
        else:
            print('you have returned the book on time no fine is required')
        Books.append(name)
        issued_books.remove(name)
        print(name, 'returned')
    else:
        print(name, 'is not belong from libaray') 
     


def library():
    while True:
        print("\n1. Add Books")
        print("2. Show Books")
        print("3. Issue Books")
        print("4. Return Books")
        print("5. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_books()
        elif choice == "2":
            show_books()
        elif choice == "3":
            issue_books()
        elif choice == "4":
            return_books()
        elif choice == "5":
            print("thankyou have a good day")
            break
        else:
            print("Invalid choice. try again,")
library()