import re
from datetime import date
import inflect
import sys

class Person:
    def __init__(self, birth_str):
        """Initialize with birth date string."""
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", birth_str):
            sys.exit("Invalid date format. Use YYYY-MM-DD.")

        try:
            self.birth_date = date.fromisoformat(birth_str)
        except ValueError:
            sys.exit("Invalid date value (check month/day).")

    def calculate_minutes(self):
        """Return total minutes from birth date to today."""
        today = date.today()
        delta = today - self.birth_date
        return delta.days * 24 * 60

    def minutes_in_words(self):
        """Convert minutes to English words (without 'and')."""
        minutes = self.calculate_minutes()
        p = inflect.engine()
        words = p.number_to_words(minutes, andword="").capitalize()
        return f"{words} minutes"

def main():
    birth_str = input("Date of Birth: ").strip()
    person = Person(birth_str)
    print(person.minutes_in_words())

if __name__ == "__main__":
    main()

