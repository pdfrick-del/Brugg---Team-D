import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CATALOG_FILE = PROJECT_ROOT / "data" / "fictional_books_catalog.csv"



def add_book():

    book_name = input("Book Name: ")
    author = input("Author: ")
    genre = input("Genre: ")
    page_count = input("Page Count/Duration Minutes: ")
    publication_year = input("Publication Year: ")
    isbn = input("ISBN Number: ")
    book_type = input("Book Type: ")

    # AC2 - Validate Required Fields
     
    if not all([
        book_name,
        author,
        genre,
        page_count,
        publication_year,
        isbn,
        book_type
    ]):
        print("Field/s is empty")
        return

    # AC3 - Prevent Duplicate ISBN
    with open(CATALOG_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for book in reader:
            if book["ISBN_Number"] == isbn:
                print("ISBN already exists")
                return

    # Generate next serial number
    with open(CATALOG_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        books = list(reader)

    serial_numbers = [
        int(book["Sr_No"])
        for book in books
        if book.get("Sr_No", "").isdigit()
    ]
    sr_no = max(serial_numbers, default=0) + 1

    # AC1 - Add Book
    with open(CATALOG_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            sr_no,
            book_name,
            author,
            genre,
            page_count,
            publication_year,
            isbn,
            book_type
        ])

    # AC4 - Success Message
    print("Book added successfully")


def update_book():

    isbn = input("Enter ISBN Number: ")

    books = []
    found = False

    with open(CATALOG_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for book in reader:

            if book["ISBN_Number"] == isbn:

                found = True

                book["Book_Name"] = input("New Book Name: ")
                book["Author"] = input("New Author: ")
                book["Genre"] = input("New Genre: ")
                book["Publication_Year"] = input("New Publication Year: ")
                book["PageCount_DurationMinutes"] = input(
                                                          
                    "New Page Count/Duration Minutes: "
                )
                book["Book_Type"] = input("New Book Type: ")

            books.append(book)

    # AC6
    if not found:
        print("Book not found")
        return

    fieldnames = [
        "Sr_No",
        "Book_Name",
        "Author",
        "Genre",
        "PageCount_DurationMinutes",
        "Publication_Year",
        "ISBN_Number",
        "Book_Type"
    ]

    with open(CATALOG_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(books)

    # AC7
    print("Book updated successfully")


def delete_book():

    isbn = input("Enter ISBN Number: ")

    books = []
    found = False

    with open(CATALOG_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for book in reader:

            if book["ISBN_Number"] == isbn:
                found = True
                continue

            books.append(book)

    # AC9
    if not found:
        print("Book not found")
        return

    fieldnames = [
        "Sr_No",
        "Book_Name",
        "Author",
        "Genre",
        "PageCount_DurationMinutes",
        "Publication_Year",
        "ISBN_Number",
        "Book_Type"
    ]

    with open(CATALOG_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(books)

    # AC8
    print("Book has been deleted")


def search_books(search_text):
    """Return catalog books matching a name, author, or ISBN query."""
    search_text = search_text.strip().casefold()
    if not search_text:
        return []

    with open(CATALOG_FILE, "r", newline="", encoding="utf-8") as file:
        books = list(csv.DictReader(file))

    return [
        book
        for book in books
        if any(
            search_text in (book.get(field) or "").casefold()
            for field in ("Book_Name", "Author", "ISBN_Number")
        )
    ]


def _display_books(books):
    """Display catalog records in a table."""
    columns = [
        ("Sr_No", "Serial No"),
        ("Book_Name", "Book Name"),
        ("Author", "Author"),
        ("Genre", "Genre"),
        ("PageCount_DurationMinutes", "Pages/Duration"),
        ("Publication_Year", "Publication Year"),
        ("ISBN_Number", "ISBN Number"),
        ("Book_Type", "Book Type"),
    ]
    headers = [label for _, label in columns]
    rows = [
        [book.get(field) or "" for field, _ in columns]
        for book in books
    ]
    widths = [
        max(len(header), *(len(row[index]) for row in rows))
        for index, header in enumerate(headers)
    ]
    border = "+" + "+".join("-" * (width + 2) for width in widths) + "+"

    def format_row(values):
        return "| " + " | ".join(
            value.ljust(width) for value, width in zip(values, widths)
        ) + " |"

    print(border)
    print(format_row(headers))
    print(border)
    for row in rows:
        print(format_row(row))
    print(border)


def search_book():
    """Prompt for a book name, author, or ISBN and display matches."""
    search_text = input("Enter a book name, author, or ISBN: ").strip()
    if not search_text:
        print("Search term cannot be empty")
        return

    books = search_books(search_text)
    if not books:
        print("No matching books found")
        return

    _display_books(books)


def view_catalog():
    with open(CATALOG_FILE, "r", newline="", encoding="utf-8") as file:
        books = list(csv.DictReader(file))

    _display_books(books)


# Main Menu

def main():
    while True:
        print("===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. Update Book")
        print("3. Delete Book")
        print("4. View Catalog")
        print("5. Exit")

        try:
            choice = input("Enter choice: ")
        except EOFError:
            print("Input ended.")
            break

        try:
            if choice == "1":
                add_book()
            elif choice == "2":
                update_book()
            elif choice == "3":
                delete_book()
            elif choice == "4":
                view_catalog()
            elif choice == "5":
                print("Goodbye")
                break
            else:
                print("Invalid choice")
        except EOFError:
            print("Input ended.")
            break


if __name__ == "__main__":
    main()