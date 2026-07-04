class Member:
  def __init__(self,member_id,name,):
    self.member_id=member_id
    self.name=name
    self.books_borrowed=[]

  def display(self):
    print("member id:",self.member_id)
    print("member name:",self.name)
    print("books borrowed:",len(self.books_borrowed))
