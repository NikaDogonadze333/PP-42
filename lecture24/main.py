from sqlalchemy import create_engine, String, Integer, Boolean
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

engine = create_engine('postgresql+psycopg2://postgres:Dreamsdemon@localhost:5432/library_db')

class Base(DeclarativeBase):
    pass

class Book(Base):
    __tablename__ = 'books'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(150), nullable=False)
    author: Mapped[str] = mapped_column(String(100), nullable=False)
    published_year: Mapped[int] = mapped_column(nullable=True)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True)

    def __repr__(self):
        return f"<Book(id={self.id}, title='{self.title}', author='{self.author}', available={self.is_available})>"

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()


def add_book(title: str, author: str, published_year: int):
    new_book = Book(title=title, author=author, published_year=published_year)
    session.add(new_book)
    session.commit()
    print(f"წარმატებით დაემატა: '{title}' - {author}")


def get_all_books():
    return session.query(Book).all()

def get_available_books():
    return session.query(Book).filter(Book.is_available == True).all()

def find_books_by_author(author_name: str):
    return session.query(Book).filter(Book.author.ilike(f"%{author_name}%")).all()


def borrow_book(book_id: int):
    book = session.query(Book).filter(Book.id == book_id).first()
    if book:
        if book.is_available:
            book.is_available = False
            session.commit()
            print(f"წიგნი გაიცა (სტატუსი შეიცვალა): '{book.title}' (ID: {book_id})")
        else:
            print(f"ყურადღება: წიგნი უკვე გატანილია! (ID: {book_id})")
    else:
        print(f"შეცდომა: წიგნი ID-ით {book_id} ვერ მოიძებნა.")


def delete_book(book_id: int):
    book = session.query(Book).filter(Book.id == book_id).first()
    if book:
        session.delete(book)
        session.commit()
        print(f"წიგნი წარმატებით წაიშალა (ID: {book_id})")
    else:
        print(f"ვალიდაციის შეცდომა: წიგნი ID-ით {book_id} არ არსებობს.")


if __name__ == "__main__":
    print("--- 1. წიგნების დამატება (Create) ---")
    add_book("ვეფხისტყაოსანი", "შოთა რუსთაველი", 1200)
    add_book("მარტოობის ასი წელი", "გაბრიელ გარსია მარკესი", 1967)
    add_book("კაცი, რომელიც იცინის", "ვიქტორ ჰიუგო", 1869)
    add_book("დათა თუთاشხია", "ჩაბუა ამირეჯიბი", 1973)
    add_book("ვეფხვის ტყავში", "ვაჟა-ფშაველა", 1901)

    print("\n--- 2. ყველა წიგნის წამოღება (Read - All) ---")
    for b in get_all_books():
        print(b)

    print("\n--- 3. ხელმისაწვდომი წიგნები (Read - Available) ---")
    for b in get_available_books():
        print(b)

    print("\n--- 4. წიგნის გატანა (Update - Borrow) ---")
    borrow_book(1)

    print("\n--- 5. წიგნის წაშლა (Delete) ---")
    delete_book(2)

session.close()