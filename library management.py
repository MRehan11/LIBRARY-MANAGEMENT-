#yahan sy ham file ko list mn convert krty hai using file handling
def load_from_file():
    books = []
    try:
        with open("D:/python/LIBRARY MANAGEMENT PROJECT/library.txt", "r") as f:
            for line in f:
                data = line.strip().split(",")

                if len(data) == 5:
                    book = {
                        "id": int(data[0]),
                        "title": data[1],
                        "author": data[2],
                        "year": int(data[3]),
                        "copies": int(data[4])
                    }
                    books.append(book)

    except FileNotFoundError:
        print("No file found, starting fresh!")

    return books


#yahan sy ham list ko file mn convert krty hai using file handling mtlab list wali syntax ko file mn convert kr deta hai
def save_to_file(books):
    with open("D:/python/LIBRARY MANAGEMENT PROJECT/library.txt", "w") as f:
        for book in books:
            line = f"{book['id']},{book['title']},{book['author']},{book['year']},{book['copies']}\n"
            f.write(line)


#yahan sy ham books ko ak list mn add kr rehy hai using while loop and validation ky sath
def add_books(books):
    while True:
        try:
            book_id = int(input("Enter BOOK-ID: "))
        except ValueError:
            print("Invalid ID!")
            continue

        title = input("Enter Title-NAME: ").strip()
        if not title:
            print("Title empty nahi ho sakta!")
            continue

        author = input("Enter Author-NAME: ").strip()
        if not author:
            print("Author empty nahi ho sakta!")
            continue

        try:
            year = int(input("Enter BOOK-Year: "))
        except ValueError:
            print("Invalid year!")
            continue

        if find_book(books, book_id):
            print("Book ID already exists!")
            continue

        book = {
            "id": book_id,
            "title": title,
            "author": author,
            "year": year,
            "copies": 5
        }

        books.append(book)
        save_to_file(books)

        print("Book added successfully!")

        again = input("Add more? (y/n): ").lower().strip()
        if again != "y":
            break

                              #yahan sy ham library mn ju book exist krti hu oski information dhundty hai aghr hugi tu ah jahe gi otherwise nahi aygi 
def find_book(books, book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    return None

# YH KOI USER AYGA APNI MRZI SY JITNI BOOKS BORROW KR LE ESSY KOI FARK NAHI PRHGA HAI BAS LIMIT HAI 5 KIU INPUT HI 5 HAI
def borrow_book(books):
    try:
        book_id = int(input("Enter book ID: "))
        qty = int(input("How many copies: "))
    except ValueError:
        print("Invalid input!")
        return

    book = find_book(books, book_id)

    if book:
        if book["copies"] >= qty:
            book["copies"] -= qty
            print("Book borrowed!")
            print("Remaining:", book["copies"])
            save_to_file(books)
        else:
            print("Not enough copies!")
    else:
        print("Book not found!")


# YH AFTER BORROW KY BD JU JITNI BOOK RETURN KREGA OSKY LEYE BANAYA GEIYA HAI
def return_book(books):
    try:
        book_id = int(input("Enter book ID: "))
        qty = int(input("How many returning: "))
    except ValueError:
        print("Invalid input!")
        return

    book = find_book(books, book_id)

    if book:
        if book["copies"] + qty <= 5:
            book["copies"] += qty
            print("Book returned!")
            print("Now copies:", book["copies"])
            save_to_file(books)
        else:
            print("Limit exceeded (max 5)")
    else:
        print("Book not found!")


# YH JUST DISPLAY BEST KRNE KE LEYE HAI DISPLAY ACHA AYHGA SARI LIST MN JU JU ITEM HUN GYN 
def display_books(books):
    if not books:
        print("Library is empty!")
        return

    print("\n--- LIBRARY BOOKS ---")
    for book in books:
        print(f"ID:{book['id']} | {book['title']} | {book['author']} | {book['year']} | Copies:{book['copies']}")


# YH LOAD WALA FUNCTION BOOKS MN STORE HU JAEHGA MEAN FILE KO LIST MN CONVERT KR DEGA 
books = load_from_file()
#YH USER SY THORI SI MASTI KY LEYE AGHR WO Y PRINT KREGA TU PROGRAM AGHY RUN KEREGA OTHERWISE RUK JAEGA 
n = input("ENTER READY? y/n: ").lower().strip()
if n != "y":
    print("Program stopped")
    exit()
print("congratulations continue your program...")    
#MENU KA POCHNA KIA CHIZ USE KRNA HAI USER NY
while True:
    print("\n--- MENU ---")
    print("1. Add Book")
   
    print("2. Find Book")
   
    print("3. Borrow Book")
    
    print("4. Return Book")
    
    print("5. Display Books")
   
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_books(books)

    elif choice == "2":
        try:
            book_id = int(input("Enter book ID to find: "))
            
            book = find_book(books, book_id)
            if book:
                print("Book exists:", book)
            else:
                print("Not found")
       
        except ValueError:
            print("Invalid ID!")

    elif choice == "3":
        borrow_book(books)

    elif choice == "4":
        return_book(books)

    elif choice == "5":
        display_books(books)

    elif choice == "6":
        print("Goodbye!")
        
        break

    else:
        print("Invalid choice!")
    break    