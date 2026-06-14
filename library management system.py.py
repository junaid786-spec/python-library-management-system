library = []
while True:
    print("==LIBRARY MANAGEMENT SYSTEM==")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Find Book")
    print("6. BOOKS price")
    print("7. Exit")
    choice = input("ENTER choose NUMBER : ")
    if choice == "1":
        name = input("ADD THE BOOK NAME: ")
        library.append(name)
        print("ADDED BOOK NAME SUCESSFULLY")
    elif choice == "2":
        if len(library) == 0:
            print("books not found")
        else:
            print("books list")
            for books in library:
                print(books)
    elif choice == "3":
        if len(library) == 0:
            print("books not avaliable")
        else:
            for books in library:
                print(books)
                print("BOOK is avaliable")
    elif choice == "4":
        if len(library) == 0:
            print("this book is not be return")     
        else:
            for books in library:
                print("this book is already return")
    elif choice == "5":
        if len(library) == 0:
            print("This book is not found")
        else:
            for books in library:
               print(books)
    elif choice == "6":
        if len(library) == 0:
            print("this is out of your range")
        else:
            for books in library:
               print("THIS BOOK PRICE IS = 4,999Rs")
               print(books)
    elif choice == "7":
        print("program exited")
        break
    else:
        print("YOUR CHOICE IS OUT OF LIST\nPLEASE CHANGE THE CHOICE ")
        break
                