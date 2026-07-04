from book import Book
from member import Member
from library import Library



library=Library()
while True:
  print("""
===== LIBRARY MANAGEMENT SYSTEM =====

1. Add Book
2. Add Member
3. Display Books
4. Display Members
5. Issue Book
6. Return Book
7. Exit
""")
  choice=int(input("enter your choice:"))
  if(choice==1):
    title=input("enter book title:")
    author=input("enter book author:")
    book_type=input("enter type of book")
    book=Book(title,author,book_type)
    library.add_book(book)

  if(choice==2):
    name=input("enter name of member:")
    member_id=int(input("enter member id:"))
    member=Member(member_id,name)
    library.add_member(member)

  if(choice==3):
    library.display_books()

  if(choice==4):
    library.display_members()

  if(choice==5):
    member_id=int(input("enter member id:"))
    book_title=input("enter book title:")
    library.issue_book(member_id,book_title)
   

  if(choice==6):
    member_id=int(input("enter member id:"))
    book_title=input("enter book title:")
    library.return_book(member_id,book_title)
    

  if(choice==7):
    print("Thank you for using the Library Management System!")
    break