# Traceability

| User Story | Code Module | Test Case | Sprint | Release |
|------------|------------|----------|--------|---------|
| Add book | library.py:add_book | test_add_book_success | Sprint-1 | v0.1 |
| Prevent duplicate | library.py:add_book | test_add_book_duplicate_id | Sprint-1 | v0.1 |
| Borrow book | library.py:borrow_book | test_borrow_available_book | Sprint-2 | v0.2 |
| Prevent double borrow | library.py:borrow_book | test_borrow_unavailable_book | Sprint-2 | v0.2 |
| Return book | library.py:return_book | test_return_book | Sprint-2 | v0.2 |
| Generate report | library.py:generate_report | test_report_header_and_entries | Sprint-3 | v0.3 |
