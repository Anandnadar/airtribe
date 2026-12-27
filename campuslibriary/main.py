
from model import LibraryItem, Book, Magazine, DVD, Member


def main():

    print("\n===== CAMPUS LIBRARY MANAGEMENT SYSTEM =====")

    # Create library items
    book = Book(
        "Introduction to Python",
        1,
        "Dr. Robert Brown"
    )

    magazine = Magazine(
        "Computer Science Monthly",
        2,
        25
    )

    dvd = DVD(
        "Python Programming Fundamentals",
        3,
        120
    )

    items = [book, magazine, dvd]

    # Display library items
    print("\n--- Library Collection ---")

    for item in items:
        print(item.describe())

    print("\nTotal library items:", LibraryItem.total_items)

    # Create members
    member1 = Member("John Smith", 101, max_items=2)
    member2 = Member("Sarah Johnson", 102)

    # Polymorphism: Calculate late fees
    print("\n--- Late Fee Calculation (3 Days) ---")

    for item in items:
        print(f"{item.title}: Rs {item.late_fee(3)}")

    # Borrow items
    print("\n--- Borrow Library Items ---")

    try:
        print(member1.borrow(book))
        print(member1.borrow(magazine))

    except ValueError as e:
        print("Error:", e)

    # Test borrowing an already borrowed item
    print("\n--- Test: Already Borrowed Item ---")

    try:
        print(member2.borrow(book))

    except ValueError as e:
        print("Error:", e)

    # Test borrowing limit
    print("\n--- Test: Borrowing Limit ---")

    try:
        print(member1.borrow(dvd))

    except ValueError as e:
        print("Error:", e)

    # Test returning an item not borrowed
    print("\n--- Test: Invalid Return ---")

    try:
        member2.return_item(book)

    except ValueError as e:
        print("Error:", e)

    # Display borrowed items
    print("\n--- Member Borrowed Items ---")

    print(f"{member1.name}: {member1.borrowed_titles()}")
    print(f"{member2.name}: {member2.borrowed_titles()}")

    # Return book after 3 days late
    print("\n--- Return Library Item ---")

    try:
        fee = member1.return_item(book, days_late=3)

        print(
            f"{member1.name} returned "
            f"'{book.title}' successfully."
        )

        print(f"Late fee: Rs {fee}")

    except ValueError as e:
        print("Error:", e)

    # Check availability
    print("\n--- Item Availability ---")

    for item in items:
        status = "Available" if item.is_available() else "Borrowed"
        print(f"{item.title}: {status}")

    # Updated borrowed list
    print("\n--- Updated Member Borrowed Items ---")

    print(f"{member1.name}: {member1.borrowed_titles()}")

    # Demonstrate encapsulation
    print("\n--- Encapsulation Test ---")

    try:
        print(book.__available)

    except AttributeError as e:
        print("Private attribute access failed:", e)

    print(
        "Availability through method:",
        book.is_available()
    )

    print("\n===== LIBRARY MANAGEMENT SYSTEM COMPLETED =====")


if __name__ == "__main__":
    main()
