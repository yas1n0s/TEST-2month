class Person:
    def __init__(self, name :str  , email : str):
        self.name = name
        self.email = email 

    def __str__(self):
        return self.name
    


class Author(Person):
    def __init__(self, name :str  , email : str , biography : str):
        self.name = name
        self.email = email 
        self.biography = biography

    def __str__(self):
        return super().__str__()

class Reader(Person):
     def __init__(self, name :str  , email : str , card_number : int):
        self.name = name
        self.email = email
        self.card_number = card_number
     def __str__(self):
         return super().__str__()

