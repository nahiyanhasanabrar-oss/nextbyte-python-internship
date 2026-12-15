# Week 5: Object-Oriented Python (Classes, Objects, Constructors, Methods & Encapsulation)


class Book:
    """Represents a book with encapsulated stock count and borrow/return actions."""

    def __init__(self, title: str, author: str, isbn: str, total_copies: int):
        if total_copies < 0:
            raise ValueError("Total copies cannot be negative.")
        self.title = title.strip()
        self.author = author.strip()
        self.isbn = isbn.strip()
        # Encapsulated internal state using leading underscore convention
        self._total_copies = total_copies
        self._available_copies = total_copies

    @property
    def available_copies(self) -> int:
        """Read-only access to currently available copies."""
        return self._available_copies

    def borrow_copy(self) -> bool:
        """Borrow one copy if available."""
        if self._available_copies > 0:
            self._available_copies -= 1
            return True
        return False

    def return_copy(self) -> bool:
        """Return a borrowed copy up to total_copies."""
        if self._available_copies < self._total_copies:
            self._available_copies += 1
            return True
        return False

    def display_info(self) -> str:
        return (
            f"'{self.title}' by {self.author} (ISBN: {self.isbn}) | "
            f"Available: {self._available_copies}/{self._total_copies}"
        )


class Member:
    """Represents a library member with encapsulated borrowed book IDs."""

    def __init__(self, member_id: str, name: str):
        self.member_id = member_id.strip().upper()
        self.name = name.strip()
        # Encapsulated list of borrowed ISBNs
        self._borrowed_isbns: list[str] = []

    def get_borrowed_books(self) -> list[str]:
        """Return a copy of borrowed ISBNs to protect internal list state."""
        return list(self._borrowed_isbns)

    def borrow_book(self, book: Book) -> None:
        if book.isbn in self._borrowed_isbns:
            print(f"  [Info] {self.name} already borrowed '{book.title}'.")
            return
        if book.borrow_copy():
            self._borrowed_isbns.append(book.isbn)
            print(f"  [Success] {self.name} borrowed '{book.title}'.")
        else:
            print(f"  [Unavailable] No copies left for '{book.title}'.")

    def return_book(self, book: Book) -> None:
        if book.isbn not in self._borrowed_isbns:
            print(f"  [Info] {self.name} does not have '{book.title}' borrowed.")
            return
        if book.return_copy():
            self._borrowed_isbns.remove(book.isbn)
            print(f"  [Returned] {self.name} returned '{book.title}'.")


def main():
    print("=== NextByte Studio - Week 5: Object-Oriented Python ===")

    # Creating Book objects
    book1 = Book("Clean Code", "Robert C. Martin", "ISBN-001", 2)
    book2 = Book("Fluent Python", "Luciano Ramalho", "ISBN-002", 1)

    # Creating Member objects
    member1 = Member("M01", "Nahiyan")
    member2 = Member("M02", "Abrar")

    print("\n--- Initial Book Status ---")
    print(" ", book1.display_info())
    print(" ", book2.display_info())

    print("\n--- Borrowing & Returning Actions ---")
    member1.borrow_book(book1)
    member2.borrow_book(book1)
    member2.borrow_book(book2)
    # Test when no copy is available
    member1.borrow_book(book2)
    # Test returning a book
    member2.return_book(book2)
    member1.borrow_book(book2)

    print("\n--- Updated Book Status ---")
    print(" ", book1.display_info())
    print(" ", book2.display_info())

    print("\n--- Member Borrowed Summary ---")
    print(f"  {member1.name} ({member1.member_id}) borrowed ISBNs: {member1.get_borrowed_books()}")
    print(f"  {member2.name} ({member2.member_id}) borrowed ISBNs: {member2.get_borrowed_books()}")


if __name__ == "__main__":
    main()