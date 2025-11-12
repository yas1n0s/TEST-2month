from people import Author



class Book:
    def __init__(self, title : str , kind : str , author : Author):
        self.title = title
        self.kind = kind
        self.author = author
