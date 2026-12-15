# Week 5: Object-Oriented Python

## Overview
Demonstrates Object-Oriented Programming in Python using a Library Book & Member example with classes, objects, constructors (`__init__`), instance methods, and encapsulation conventions.

## Classes & Encapsulation
- **`Book`:** Initializes book details and copy counts in `__init__`, exposes read-only availability via `@property`, and updates stock safely through `borrow_copy()` and `return_copy()`.
- **`Member`:** Tracks member info and keeps borrowed book ISBNs encapsulated (`_borrowed_isbns`) with controlled access through `borrow_book()`, `return_book()`, and `get_borrowed_books()`.

## How to Run
```bash
python3 week5.py


Author

MD Robiul Islam Nahiyan 

GitHub: @nahiyanhasanabrar-oss
