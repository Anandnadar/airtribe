
from abc import ABC, abstractmethod


# Abstract Parent Class
class LibraryItem(ABC):

    total_items = 0

    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id
        self.__available = True

        LibraryItem.total_items += 1

    def is_available(self):
        return self.__available

    def mark_borrowed(self):
        self.__available = False

    def mark_returned(self):
        self.__available = True

    @abstractmethod
    def late_fee(self, days_late):
        pass


# Book Class
class Book(LibraryItem):

    def __init__(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author

    def late_fee(self, days_late):
        return days_late * 2

    def describe(self):
        return (
            f"Book: {self.title}, "
            f"Author: {self.author}, "
            f"ID: {self.item_id}"
        )


# Magazine Class
class Magazine(LibraryItem):

    def __init__(self, title, item_id, issue_number):
        super().__init__(title, item_id)
        self.issue_number = issue_number

    def late_fee(self, days_late):
        return days_late * 1

    def describe(self):
        return (
            f"Magazine: {self.title}, "
            f"Issue Number: {self.issue_number}, "
            f"ID: {self.item_id}"
        )


# DVD Class
class DVD(LibraryItem):

    def __init__(self, title, item_id, duration_minutes):
        super().__init__(title, item_id)
        self.duration_minutes = duration_minutes

    def late_fee(self, days_late):
        return days_late * 5

    def describe(self):
        return (
            f"DVD: {self.title}, "
            f"Duration: {self.duration_minutes} minutes, "
            f"ID: {self.item_id}"
        )


# Member Class
class Member:

    def __init__(self, name, member_id, max_items=3):
        self.name = name
        self.member_id = member_id
        self.max_items = max_items
        self.__borrowed = []

    def borrow(self, item):

        if not item.is_available():
            raise ValueError(
                f"'{item.title}' is already borrowed."
            )

        if len(self.__borrowed) >= self.max_items:
            raise ValueError(
                f"{self.name} has reached the borrowing "
                f"limit of {self.max_items} items."
            )

        self.__borrowed.append(item)
        item.mark_borrowed()

        return f"{self.name} borrowed '{item.title}' successfully."

    def return_item(self, item, days_late=0):

        if item not in self.__borrowed:
            raise ValueError(
                f"{self.name} has not borrowed '{item.title}'."
            )

        fee = item.late_fee(days_late)

        self.__borrowed.remove(item)
        item.mark_returned()

        return fee

    def borrowed_titles(self):
        return [item.title for item in self.__borrowed]
