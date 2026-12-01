class Publisher:
    pass

class Book(Publisher):
    def __init__(self, title, author):
        self.title = title
        self.author = author

class Python(Book):
    def __init__(self, title, author, price, pages):
        Book.__init__(self, title, author)
        self.price = price
        self.pages = pages

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)
        print("Pages:", self.pages)

p = Python("Python Programming", "Guido", 500, 350)
p.display()
