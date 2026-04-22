books=[]
issued_books=[]

# ^ ADD books
def add_books():

    name=input("Enter the name of the books:")
    books.append(name)
    print("books added")
    
    
# ^ SHOW books
def show_books():

    if len(books) == 0:
        print("No books available")
    else:
        print("books available")
        for b in books:
            print(b)
            
# ^ ISSUE books
def issue_books():

    show_books()
    name=input("The books name:")
    if name in books:
        books.remove(name)
        issued_books.append(name)
        print("books issued")
    else:
        print("There is no book to issue")
        
# ^ RETURN books
def return_books():
    
    name=input("The books name:")
    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print("books returned")
    else:
        print("No books returned")
        
        
        
        
# ! MAIN BODY
def library ():
    
    while True:
        print("\n1.Add books")
        print("2.Show books")
        print("3.Issue books")
        print("4.Return books")
        print("5.Exit")
        
        choice = int(input("Enter your choice:"))
        
        if choice == 1:
            add_books()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_books()
        elif choice == 4:
            return_books()
        elif choice == 5:
            print("Thank you")
            break
        else:
            print("Invalid choice")
            break
        
#! RUN
library()