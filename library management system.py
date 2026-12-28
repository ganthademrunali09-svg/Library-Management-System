#Add new books 
books=[]

def add_book(books):

    book_id=input("Enter book id:")
    book_name=input("Enter book name:")
    author_name=input("Enter author name:")

    book={
    "Book_id":book_id,
    "Book_name":book_name,
    "Author_name":author_name,
    "Status": "Available"
}
    
    books.append(book)
    print("Book added successfully")

#Display books

def display_book(books):
    if len(books)==0:
        print("Book is not available")
    else:
        for book in books:
            print(book)

#Search book_id

def search_book(books):
    search_id=input("Enter book_id:")
    for book in books:
        if search_id==book["Book_id"]:
            print(book)
            break
    else:
        print("Book is not found")
    
#Issue book

def issue_book(books):
    book_id=input("Enter the book_id to issue:")
    for book in books:
        if book["Book_id"]==book_id:
            if book["Status"]=="Available":
                student_name=input("Enter the student name:")
                roll_no=input("Enter the student roll number:")
                book["student_name"]=student_name
                book["roll_no"]=roll_no
                book["Status"]="Issued"
                print("Book issued successfully")
            else:
                print("Book is already issued")
            return
    print("Book is not found")

#Return book

def return_book(books):
    book_id=input("Enter the book_id to return:")
    for book in books:
        if book["Book_id"]==book_id:
            if book["Status"]=="Issued":

                book["Status"]="Available"
                book.pop("Student_name",None)
                book.pop("roll_no",None)
                print("Book returned successfully")
            else:
                print("Book is already available")
        
            return
    print("Book is not found")

#Prevent Duplicate id

def duplicate_book(books):

    book_id=int(input("Enter the book id:"))

    found=False
    for book in books:
        if book["Book_id"]==book_id:
            found=True
            break
    if found:
        print("Book ID already exists. Cannot add duplicate book")
        return

#Delete book

def delete_book(books):
    book_id=input("Enter the book_id to delete:")
    for book in books:
        if book["Book_id"]==book_id:
            if book["Status"]=="Available":
                books.remove(book)
                print("Book deleted successfully")
            else:
                print("Cannot delete issued book")
            return

    print("Book not found")

#Search book by name

def search_book_by_name(books):
    book_name=input("Enter book_name:")
    found=False

    for book in books:
        if book["Book_name"].lower()==book_name.lower():
            print(book)
            found = True

    if found==False:
        print("Book not found")

#display available books

def display_available_book(books):
    found = False

    for book in books:
        if book["Status"]=="Available":
            print(book)
            found = True

    if found==False:
        print("No available books")

#Display issued book

def display_issued_book(books):
    found = False

    for book in books:
        if book["Status"]=="Issued":
            print(book)
            found = True

    if found==False:
        print("No books are currently issued.")
#Count total books

def total_count_book(books):
    total_books=len(books)
    print("Total number of books:",total_books)

#Count Available and issued books

def count_Available_and_Issued_book(books):
    available_books=0
    issued_books=0
    for book in books:
        if book["Status"]=="Available":
            available_books+=1
            print("Available books:",available_books)
        elif book["Status"]=="Issued":
            issued_books+=1
            print("Issued books:",issued_books)

#Display issued books details

def display_issued_book_Details(books):
     
           
     found = False
     for book in books:
            if book["Status"]=="Issued":
               print("book ID:",book["book_id"])
               print("book Name:",book["book_name"])
               print("Student Name:",book["student_name"])
               print("Roll_Number:",book["roll_no"])
               print("-----------------------------")
               found = True
    
    
     if not found:
        print("No books currently issued")

# Main function

def main():
    while True:

        print("===========LIBRARY MANAGEMENT SYSTEM===========")
        print("1. Add a book")
        print("2. Display all books")
        print("3. Search for a book")
        print("4. Issue book")
        print("5. Return a book")
        print("6. Duplicate book")
        print("7. Delete book")
        print("8. Search book by name")
        print("9. Display Available Books")
        print("10. Display Issued Books")
        print("11.Count Total Books")
        print("12.Count Available and Issued Books")
        print("13. Display Issued Book Details")



        choice=int(input("Enter your choice:"))
        match choice:

            case 1:
                for i in range(5):
                    print(f"\nEnter details of book {i+1}")
                    add_book(books)
            case 2:
                display_book(books)
            case 3:
                search_book(books)
            case 4:
                issue_book(books)
            case 5:
                return_book(books)
            case 6:
                duplicate_book(books)
            case 7:
                delete_book(books)
            case 8:
                search_book_by_name(books)
            case 9:
                display_available_book(books)
            case 10:
                display_issued_book(books)
                    
            case 11:
                total_count_book(books)
            case 12:
                 count_Available_and_Issued_book(books) 
            case 13:
                display_issued_book_Details(books) 
            case 14: 
                print("Thank you for using library management system")

                break
            case 15:
                print("Invalid choice please try again!")
main()                                                     
    
