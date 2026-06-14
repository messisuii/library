class Books:
    def __init__(self,title,author):
        self.title = title
        self.author = author
        self.is_borrowed =False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print("It has beeen confirmed that you have borrowed a book titled:", self.title)
        else:
            print(self.title ,"is already borrowed.")
    def returned(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print("Thank you for returning the book titled:", self.title)
        else:
            print(self.title,"has already been returned")

b1 = Books("Hunger games","Jk Rowling")
b1.borrow()
b1.returned()
b2 = Books("Diary of the wimpy kid","Ayomide Adasonla")
b2.borrow()
b2.returned()
b3 = Books("I am Malala","Malala Youszafi")
b3.borrow()
b3.returned()