# BookNook QA Test Plan

## 1. Introduction & Scope

This document outlines the comprehensive testing strategy for **BookNook QA Demo**, a small online bookstore web application. The scope includes:

- User registration and login functionality
- Book browsing and searching
- Shopping cart management
- Order placement and checkout
- API endpoints validation
- Performance and load testing

## 2. Features to be Tested

### Features In Scope:
- User Registration (valid and invalid data)
- User Login (valid and invalid credentials)
- Book Listing and Display
- Add to Cart functionality
- Cart Management (view, update quantity)
- Checkout and Order Confirmation
- REST API endpoints (Register, Login, Get Books, Add to Cart, Checkout)

### Features Out of Scope:
- Payment gateway integration (using fake checkout)
- Email notifications
- Admin dashboard
- Advanced search and filtering
- User account management (profile update, password reset)

## 3. Test Strategy

### 3.1 Testing Levels

1. **Unit Testing**: API endpoint validation
2. **Integration Testing**: User workflows (Register → Login → Browse → Cart → Checkout)
3. **System Testing**: End-to-end user journeys
4. **Performance Testing**: Load testing with concurrent users

### 3.2 Testing Types

| Testing Type | Tool/Framework | Description |
|---|---|---|
| Manual Testing | Excel/CSV | Test cases for exploratory and smoke testing |
| UI Automation | Selenium (Python/Pytest) | Automated UI test scenarios |
| API Testing | Postman | API endpoint validation with test scripts |
| Performance Testing | JMeter | Load testing and response time analysis |

### 3.3 Test Levels Distribution

- **Manual Tests**: 5 test cases covering critical user workflows
- **Automated UI Tests**: 8 Selenium test scenarios (Page Object Model)
- **API Tests**: 5 API endpoints with validation
- **Performance Tests**: 2 thread groups (Browse Books, Order Workflow)

## 4. Entry & Exit Criteria

### Entry Criteria:
- Application is deployed and running
- Backend API is accessible on port 5000
- Frontend is accessible on port 3000
- Database is initialized with sample data
- All test environments are configured

### Exit Criteria:
- All manual test cases have been executed
- Selenium automation suite passes with 100% success rate
- All API endpoints return expected status codes and responses
- JMeter load test completes without critical errors
- Test reports are generated and documented

## 5. Risks & Assumptions

### Risks:
- Database persistence issues during testing
- Race conditions in concurrent load tests
- Browser compatibility issues with Selenium

### Assumptions:
- Testing is performed on a local development environment
- Sample data is consistent across test runs
- Network connectivity is stable
- Test account credentials remain unchanged

## 6. Test Deliverables

1. **Manual Test Cases** (`manual-tests/BookNook_TestCases.csv`)
2. **Selenium Test Suite** (`tests/selenium/test_booknook.py`)
3. **Postman API Collection** (`api-tests/BookNook_API_Collection.json`)
4. **JMeter Test Plan** (`performance/BookNook_LoadTest.jmx`)
5. **Test Reports** (HTML pytest report, JMeter summary report)
6. **Documentation** (XPath examples, RTM, this Test Plan)

---

## How to Execute

### Selenium Tests:
\`\`\`bash
cd tests/selenium
pip install -r requirements.txt
pytest test_booknook.py --html=../../reports/selenium_report.html
\`\`\`

### Postman Collection:
- Import `BookNook_API_Collection.json` into Postman
- Set `base_url` environment variable to `http://localhost:5000`
- Run collection with tests

### JMeter Load Test:
\`\`\`bash
jmeter -n -t performance/BookNook_LoadTest.jmx -l performance/results.jtl -j performance/jmeter.log
