import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CATALOG_FILE = PROJECT_ROOT / "data" / "fictional_books_catalog.csv"


def load_books():
    """Load catalog records, returning an empty list if unavailable."""
    try:
        with open(CATALOG_FILE, "r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))

    except FileNotFoundError:
        return []


def display_books(books):
    """Print catalog records in aligned columns."""
    if len(books) == 0:
        print("No matching books found")
        return

    columns = [
        ("Book Name", "Book_Name"),
        ("Author", "Author"),
        ("Genre", "Genre"),
        ("Year", "Publication_Year"),
        ("Average Rating", "Average_Rating"),
        ("ISBN", "ISBN_Number"),
        ("Book Type", "Book_Type"),
    ]

    widths = [
        max(len(label), *(len(str(book.get(field, ""))) for book in books))
        for label, field in columns
    ]

    header = " | ".join(
        label.ljust(width)
        for (label, _), width in zip(columns, widths)
    )
    separator = "-+-".join("-" * width for width in widths)

    print(header)
    print(separator)

    for book in books:
        print(" | ".join(
            str(book.get(field, "")).ljust(width)
            for (_, field), width in zip(columns, widths)
        ))


def filter_by_title(books):
    """Return books whose titles contain the entered text."""
    title = input("Enter title or part of title: ").lower()

    filtered_books = []

    for book in books:

        if title in book["Book_Name"].lower():
            filtered_books.append(book)

    return filtered_books


def filter_by_author(books):
    """Return books whose authors contain the entered text."""
    author = input("Enter author name: ").lower()

    filtered_books = []

    for book in books:

        if author in book["Author"].lower():
            filtered_books.append(book)

    return filtered_books


def filter_by_year(books):
    """Return books matching the entered publication year."""
    year = input("Enter publication year: ")

    filtered_books = []

    for book in books:

        if book["Publication_Year"] == year:
            filtered_books.append(book)

    return filtered_books


def filter_by_genre(books):
    """Return books matching the entered genre."""
    genre = input("Enter genre: ").lower()

    filtered_books = []

    for book in books:

        if genre == book["Genre"].lower():
            filtered_books.append(book)

    return filtered_books


def sort_by_title(books):
    """Sort books by title."""
    return sorted(
        books,
        key=lambda book: book["Book_Name"].lower()
    )


def sort_by_author(books):
    """Sort books by author."""
    return sorted(
        books,
        key=lambda book: book["Author"].lower()
    )


def sort_by_year(books):
    """Sort books by publication year."""
    return sorted(
        books,
        key=lambda book: int(book["Publication_Year"])
    )


def sort_by_genre(books):
    """Sort books by genre."""
    return sorted(
        books,
        key=lambda book: book["Genre"].lower()
    )


def choose_sort(books):
    """Prompt for a sort order and return the sorted books."""
    if len(books) == 0:
        print("No books available")
        return

    print("Sort Options")
    print("1. Title")
    print("2. Author")
    print("3. Publication Year")
    print("4. Genre")

    choice = input("Choose sort option: ")

    if choice == "1":
        return sort_by_title(books)

    elif choice == "2":
        return sort_by_author(books)

    elif choice == "3":
        return sort_by_year(books)

    elif choice == "4":
        return sort_by_genre(books)

    else:
        print("Invalid choice")
        return


def filter_and_sort():
    """Filter catalog records, then sort the matching books."""
    books = load_books()

    if len(books) == 0:
        print("No books available")
        return

    print("Filter Options")
    print("1. Title")
    print("2. Author")
    print("3. Publication Year")
    print("4. Genre")

    filter_choice = input("Choose filter option: ")

    if filter_choice == "1":
        books = filter_by_title(books)

    elif filter_choice == "2":
        books = filter_by_author(books)

    elif filter_choice == "3":
        books = filter_by_year(books)

    elif filter_choice == "4":
        books = filter_by_genre(books)

    else:
        print("Invalid choice")
        return

    if len(books) == 0:
        print("No matching books found")
        return

    sorted_books = choose_sort(books)
    if sorted_books is not None:
        display_books(sorted_books)


def filter_menu():
    """Prompt for a catalog filter and display matching books."""
    books = load_books()

    if len(books) == 0:
        print("No books available")
        return

    print("\nFilter Options")
    print("1. Title")
    print("2. Author")
    print("3. Publication Year")
    print("4. Genre")

    choice = input("Choose option: ")

    if choice == "1":
        books = filter_by_title(books)

    elif choice == "2":
        books = filter_by_author(books)

    elif choice == "3":
        books = filter_by_year(books)

    elif choice == "4":
        books = filter_by_genre(books)

    else:
        print("Invalid choice")
        return

    display_books(books)


def main():
    """Run the standalone filter and sort menu."""
    while True:
        print("======= Filter Or Sort Books ========")
        print("1. Filter")
        print("2. Sort")
        print("3. Filter and Sort")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            filter_menu()
        elif choice == "2":
            sorted_books = choose_sort(load_books())
            if sorted_books is not None:
                display_books(sorted_books)
        elif choice == "3":
            filter_and_sort()
        elif choice == "4":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
