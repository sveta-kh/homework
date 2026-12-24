from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

engine = create_engine("postgresql+psycopg2://postgres:Sveta123456@localhost:5432/Lecture36_Library")

class Base(DeclarativeBase):
    pass

class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key = True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    author: Mapped[str] = mapped_column(String(255), nullable=False)
    published_year: Mapped[int] = mapped_column(nullable=False)
    is_available: Mapped[bool] = mapped_column(default=True, nullable=False)

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

#ADD
def add_book(title, author, published_year):
    book = Book(title=title, author=author, published_year=published_year)
    session.add(book)
    session.commit()

    print(f"Book added: {book.title}")

add_book("1984", "George Orwell", 1949)
add_book("Animal Farm", "George Orwell", 1945)
add_book("The Kite Runner", "Khaled Hosseini", 2003)
add_book("A Thousand Splendid Sun", "Khaled Hosseini", 2007)
add_book("The Little Prince", "Antonie de Saint-Exupery", 1943)

#READ
def get_all_books():
    return session.query(Book).all()

books = get_all_books()
print("All Books:")

for book in books:
    print(book.id, book.title, book.author, book.published_year, book.is_available)

def get_available_books():
    return session.query(Book).filter(Book.is_available == True).all()

books = get_available_books()
print("Available Books:")

for book in books:
    print(book.id, book.title, book.is_available)

def find_book_by_author(author):
    return(session.query(Book).filter(Book.author == author).all())

books =find_book_by_author("George Orwell")
print("Books by Author:")
for book in books:
    print(book.id, book.title, book.author)

#UPDATE
def borrow_book(book_id):
    book = session.query(Book).filter(Book.id == book_id).first()

    if book is not None:
        book.is_available = False
        session.commit()
        print(f"Book borrowed: {book.title}")
    else:
        print(f"Book with ID: {book_id} not found.")

borrow_book(19)

#DELETE
def delete_book(book_id):
    book = session.query(Book).filter(Book.id == book_id).first()

    if book is not None:
        session.delete(book)
        session.commit()
        print(f"Book: {book.title} deleted successfully.")
    else:
        print(f"Book with ID: {book_id} not found.")

delete_book(21)

session.close()



