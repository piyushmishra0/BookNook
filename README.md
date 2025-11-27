# BookNook QA Demo

A complete QA portfolio project demonstrating comprehensive testing practices for a small online bookstore web application.

## Project Overview

**BookNook** is a simple e-commerce platform built as a demonstration project for QA automation. The application includes user registration, book browsing, shopping cart, and checkout functionality.

### Tech Stack

**Backend:**
- Node.js with Express.js
- SQLite database
- REST API endpoints

**Frontend:**
- HTML5, CSS3, Vanilla JavaScript
- Responsive design
- Modal-based forms

**Testing:**
- Selenium (Python/Pytest) for UI automation
- Postman for API testing
- JMeter for performance testing
- GitHub Actions for CI/CD

## Project Structure

\`\`\`
booknook-qa-demo/
├── backend/
│   ├── server.js                 # Express server with API endpoints
│   ├── package.json              # Node dependencies
│   └── database.db               # SQLite database
├── frontend/
│   └── index.html                # Single-page application
├── tests/
│   └── selenium/
│       ├── requirements.txt       # Python dependencies
│       ├── conftest.py           # Pytest configuration
│       ├── test_booknook.py      # Main test suite
│       └── pages/                # Page Object Model
│           ├── base_page.py
│           ├── home_page.py
│           ├── login_page.py
│           ├── register_page.py
│           └── cart_page.py
├── api-tests/
│   └── BookNook_API_Collection.json  # Postman collection
├── performance/
│   └── BookNook_LoadTest.jmx     # JMeter test plan
├── manual-tests/
│   └── BookNook_TestCases.csv    # Manual test cases
├── docs/
│   ├── TestPlan.md               # Test strategy document
│   ├── RTM.md                    # Requirements Traceability Matrix
│   └── XPathExamples.md          # XPath selector documentation
├── .github/workflows/
│   └── ci.yml                    # GitHub Actions CI pipeline
└── README.md                     # This file
\`\`\`

## Getting Started

### Prerequisites

- Node.js (v14+)
- Python (3.9+)
- pip (Python package manager)
- Chrome browser (for Selenium tests)
- JMeter (for performance testing)
- Postman (optional, for API testing via GUI)

### Backend Setup

1. Navigate to backend directory:
\`\`\`bash
cd backend
\`\`\`

2. Install dependencies:
\`\`\`bash
npm install
\`\`\`

3. Start the backend server:
\`\`\`bash
npm start
\`\`\`

The API will be running on `http://localhost:5000`

**Verify backend is running:**
\`\`\`bash
curl http://localhost:5000/health
# Should return: {"status":"ok"}
\`\`\`

### Frontend Setup

1. Open frontend in a web browser:
\`\`\`bash
# On Mac/Linux
open frontend/index.html

# Or simply open the file in your browser
# Navigate to: file:///path/to/booknook-qa-demo/frontend/index.html
\`\`\`

The application will be accessible on file:// protocol or you can serve it using:
\`\`\`bash
cd frontend
python -m http.server 3000
# Now accessible at http://localhost:3000
\`\`\`

## Running Tests

### Selenium Automation Tests

1. Install Python dependencies:
\`\`\`bash
cd tests/selenium
pip install -r requirements.txt
\`\`\`

2. Run all tests:
\`\`\`bash
pytest test_booknook.py -v
\`\`\`

3. Run specific test class:
\`\`\`bash
pytest test_booknook.py::TestBookNookLogin -v
\`\`\`

4. Generate HTML report:
\`\`\`bash
pytest test_booknook.py --html=../../reports/selenium_report.html --self-contained-html
\`\`\`

**Test Coverage:**
- User Registration (valid data)
- User Login (valid and invalid credentials)
- Browse Books listing
- Add to Cart functionality
- Complete Checkout workflow

### Postman API Tests

1. Import collection into Postman:
   - Open Postman
   - Click "Import"
   - Select `api-tests/BookNook_API_Collection.json`

2. Set environment variable:
   - Click "Manage Environments"
   - Create new environment: `BookNook`
   - Add variable: `base_url` = `http://localhost:5000`

3. Run collection:
   - Click "Runner"
   - Select collection and environment
   - Click "Start Run"

**API Endpoints Tested:**
- `POST /api/register` - User registration
- `POST /api/login` - User login
- `GET /api/books` - Get all books
- `POST /api/cart` - Add to cart
- `POST /api/checkout` - Process checkout

### JMeter Performance Tests

1. Open JMeter GUI:
\`\`\`bash
jmeter
\`\`\`

2. Open test plan:
   - File → Open
   - Select `performance/BookNook_LoadTest.jmx`

3. Run the test:
   - Click "Run" or press Ctrl+Enter
   - View results in "View Results in Table" listener

4. Or run from command line:
\`\`\`bash
jmeter -n -t performance/BookNook_LoadTest.jmx \
        -l performance/results.jtl \
        -j performance/jmeter.log \
        -g performance/results.jtl
\`\`\`

**Load Test Scenarios:**
- Browse Books: 5 threads, 10 loops (50 requests)
- Order Workflow: 3 threads, 5 loops (15 requests)

### Manual Test Cases

Review and execute test cases manually:
\`\`\`bash
# Open in Excel or text editor
cat manual-tests/BookNook_TestCases.csv
\`\`\`

Test cases include:
1. Valid User Registration
2. Valid User Login
3. Invalid Credentials Login
4. View Books List
5. Add Book to Cart and Checkout

## Documentation

### Test Plan
See `docs/TestPlan.md` for comprehensive testing strategy covering:
- Scope and features to be tested
- Test levels and types
- Entry/exit criteria
- Risks and assumptions

### Requirements Traceability Matrix
See `docs/RTM.md` for mapping of requirements to test cases and automation scripts.

### XPath Examples
See `docs/XPathExamples.md` for detailed explanation of XPath locators used in Selenium tests:
1. Login button selection by text
2. Modal-specific button selection
3. Multiple button selection and iteration

## CI/CD Pipeline

GitHub Actions workflow is configured in `.github/workflows/ci.yml`

### Workflow Steps:
1. Python environment setup (3.10, 3.11)
2. Node.js backend server startup
3. Selenium test execution in headless mode
4. Test report generation and upload as artifacts
5. API tests using Newman (Postman CLI)

### View Results:
- Go to GitHub Actions tab
- Select the latest workflow run
- Download artifacts (selenium-report, api-test-report)

## Sample Project Descriptions for Portfolio

Use these descriptions when applying for QA roles:

### Option 1 (Technical Focus):
"Built end-to-end QA automation suite for BookNook e-commerce app using Selenium (Python/Pytest) with Page Object Model. Implemented Postman API tests, JMeter load testing, and CI/CD pipeline via GitHub Actions. 14+ test scenarios with cross-browser coverage."

### Option 2 (Comprehensive Approach):
"Developed complete QA portfolio demonstrating manual testing, UI automation, API validation, and performance testing. Created reusable Selenium page objects, comprehensive test documentation including RTM, and automated CI/CD workflow. 100% requirements coverage across 5 test cases and 8 automated scenarios."

### Option 3 (Skills-Focused):
"QA automation project showcasing expertise in Selenium, Postman, JMeter, and pytest. Implemented advanced XPath locators, performance testing with concurrent load simulation, and GitHub Actions CI/CD integration. Full documentation including test plan, RTM, and API collection."

### Option 4 (Quick Version - 200 chars):
"Complete QA automation suite: Selenium UI tests, Postman API validation, JMeter load testing, CI/CD with GitHub Actions. Full documentation and 14+ test scenarios."

## Common Issues & Solutions

### Issue: Backend server won't start
\`\`\`bash
# Kill existing process
lsof -ti:5000 | xargs kill -9
# Restart
npm start
\`\`\`

### Issue: Selenium tests fail to find elements
- Ensure backend and frontend are running
- Verify frontend is accessible at file:// or http://localhost:3000
- Check Chrome driver is installed: `chromedriver --version`

### Issue: JMeter GUI won't open
\`\`\`bash
# Try using non-GUI mode instead
jmeter -n -t performance/BookNook_LoadTest.jmx
\`\`\`

### Issue: Python dependencies conflict
\`\`\`bash
# Create fresh virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r tests/selenium/requirements.txt
\`\`\`

## Contributing & Extending

To add new test scenarios:

1. **UI Tests**: Add test methods to `tests/selenium/test_booknook.py`
2. **API Tests**: Import Postman collection and add new requests
3. **Performance Tests**: Add thread groups to `performance/BookNook_LoadTest.jmx`
4. **Manual Tests**: Add rows to `manual-tests/BookNook_TestCases.csv`

## Future Enhancements

- [ ] Add Cucumber BDD scenarios
- [ ] Implement database validation tests
- [ ] Add accessibility testing (WCAG)
- [ ] Create custom HTML test report template
- [ ] Add visual regression testing
- [ ] Implement API contract testing

## Resources

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Pytest Docs](https://docs.pytest.org/)
- [Postman API Testing](https://learning.postman.com/)
- [JMeter User Manual](https://jmeter.apache.org/usermanual/)
- [GitHub Actions](https://docs.github.com/en/actions)

## License

This project is provided for portfolio demonstration purposes.

---

**Last Updated**: November 27, 2025
**Version**: 1.0.0
