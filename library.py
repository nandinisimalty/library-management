class Library:
  def __init__(self):
    self.books=[]
    self.members=[]

  def add_book(self,book):
    self.books.append(book)
    print("book added successfully!!!")

  def display_books(self):
    for book in self.books:
      book.display()

  def add_member(self,member):
    self.members.append(member)
    print("member added successfully")

  def display_members(self):
    for member in self.members:
      member.display()

  def issue_book(self,member_id,book_title):
    for member in self.members:
      if(member.member_id==member_id):
        for book in self.books:
          if(book.title==book_title):
            if(book.is_issued==False):
              book.is_issued=True
              member.books_borrowed.append(book)
              print("book issued successfully!!")
            else:
              print("book already issued by someone...")
    print("member not found")

  def return_book(self,member_id,book_title):
    for member in self.members:
      if(member.member_id==member_id):
        for book in member.books_borrowed:
          if(book.title==book_title):
            book.return_book()
            return
            member.books_borrowed.remove(book)
    print("member not found")
  