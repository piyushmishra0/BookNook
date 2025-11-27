# Requirements Traceability Matrix (RTM)

## Overview
This matrix maps requirements to test cases and automation scripts to ensure complete test coverage.

| Requirement ID | Requirement Description | Manual Test Case ID | Automated Test Case | Automation Script Name |
|---|---|---|---|---|
| REQ-001 | User should be able to register with email and password | TC001 | Yes | test_valid_registration |
| REQ-002 | User should be able to login with valid email and password | TC002 | Yes | test_valid_login |
| REQ-003 | User should receive error message for invalid login credentials | TC003 | Yes | test_invalid_login_credentials |
| REQ-004 | Users should be able to view list of all available books | TC004 | Yes | test_browse_books_list |
| REQ-005 | Users should be able to add books to cart with specified quantity | TC005 | Yes | test_add_book_to_cart |
| REQ-006 | Users should be able to complete checkout and receive order confirmation | TC005 | Yes | test_place_order_and_verify_confirmation |
| REQ-007 | API should provide registration endpoint (POST /api/register) | N/A | Yes | Register User (Postman) |
| REQ-008 | API should provide login endpoint (POST /api/login) | N/A | Yes | Login User (Postman) |
| REQ-009 | API should provide books listing endpoint (GET /api/books) | N/A | Yes | Get All Books (Postman) |
| REQ-010 | API should handle add to cart (POST /api/cart) | N/A | Yes | Add to Cart (Postman) |
| REQ-011 | API should process checkout (POST /api/checkout) | N/A | Yes | Checkout (Postman) |
| REQ-012 | API response time should be under 500ms | N/A | Yes | Response time assertions (Postman) |
| REQ-013 | System should handle 5+ concurrent users browsing books | N/A | Yes | Browse Books - Load Test (JMeter) |
| REQ-014 | System should handle 3+ concurrent users placing orders | N/A | Yes | Order Workflow - Load Test (JMeter) |

## Coverage Summary

- **Total Requirements**: 14
- **Manual Test Coverage**: 6 requirements (43%)
- **Automated Test Coverage**: 8 requirements (57%)
- **Overall Coverage**: 100%
