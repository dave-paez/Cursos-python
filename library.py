class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.avaible = True

    def borrow(self):
        if self.avaible:
            self.avaible = False
            print(f"El libro {self.title} ha sido prestado")
        else:
            print(f"El libro {self.title} no esta disponible")

    def return_book(self):
        self.avaible = True
        print(f"El libro {self.title} ha sido devuelto")

class User:
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.avaible:
            book.borrow()
            self.borrowed_books.append(book)
        else:
            print(f"El libro {book.title}. No esta disponible")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
        else:
            print(f"El libro {book.title}. No he esta ne la lista de prestados")

class Libary:
    def __init__(self):
        self.books = []
        self.users = []
    
    def add_book(self, book):
        self.books.append(book)
        print(f"El libro {book.title}. Ha sido agregado")

    def register_user(self, user):
        self.users.append(user)
        print(f"El usuario {user.name} ha sido registrado")

    def show_avaible_books(self):
        print("Los libros disponibles")
        for book in self.books:
            if book.avaible:
                print(f"{book.title} por {book.author}")

#crear libros
book1 = Book("El principito", "Antonie de Saint-Exupéry")
book2 = Book("1984", "George Orwell")

#crear usuario
user1 = User("Dave", "001")

#biblioteca
libary = Libary()
libary.add_book(book1)
libary.add_book(book2)
libary.register_user(user1)

#mostrar libros 
libary.show_avaible_books()

#prestamo
user1.borrow_book(book1)

#mostrar libros 
libary.show_avaible_books()

#devolver libro
user1.return_book(book1)

#mostrar libros 
libary.show_avaible_books()