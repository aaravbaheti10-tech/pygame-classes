class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
    def showinfo(self):
        print(f"""
    -------------info----------
     Title : {self.title}
     Author : {self.author} """)
class Ebook(Book):
    def __init__(self, title, author, downloadable):
        super().__init__(title, author)
        self.downloadable = downloadable
    def download(self):
        if self.downloadable == "yes":
            print(f"{self.title} is downloading")
        else:
            print(f"{self.title} is not downloadable")
class Audiobook(Book):
    def __init__(self, title, author,sound):
        super().__init__(title, author)
        self.sound = sound
    def sample(self):
        if self.sound == "yes":
            print(f"playing sample of {self.title}")
        else:
            print(f"we cannot play the sample of {self.title}")
print(f"""
    ----------------online library---------------
        1. add book
        2. remove book
        3. book info
        4. exit""")
option = int(input("what would you like to do? "))
while True:
    if option == 1:
        book = input("enter the title of the book:")
        author = input("enter the authors name: ")
        type = input("is it a book, ebook, or audiobook? ")
        if type == "book":
            user = type(book, author)
    

        