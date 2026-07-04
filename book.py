class Book:
  def __init__(self,title,author,book_type):
    self.title=title
    self.author=author
    self.book_type=book_type
    self.is_issued=False

  def issued_book(self):
    if(self.is_issued==False):
      self.is_issued=True
      print("book issued successfully!!")
    else:
      print("book already issued by someone...try later!!")

  def return_book(self):
    if(self.is_issued==True):
      self.is_issued=False
      print("book returned successfully...thank you!!")
    else:
      print("book already available in library...")

  def display(self):
    print("title:",self.title)
    print("author:",self.author)
    print("book_type:",self.book_type)
    if(self.is_issued==False):
      print("status:availabe")
    else:
      print("status:issued")