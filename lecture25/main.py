from models import SessionLocal, Book


def main():
    session = SessionLocal()
    try:
        books = session.query(Book).all()
        print("წიგნები ბაზაში:", books)
    finally:
        session.close()


if __name__ == "__main__":
    main()