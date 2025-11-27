import pytest
import sys
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Add pages directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'pages'))

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.cart_page import CartPage

class TestBookNookRegistration:
    """Test suite for user registration."""
    
    def test_valid_registration(self, driver, base_url):
        """Test successful user registration."""
        driver.get(base_url)
        home_page = HomePage(driver, base_url)
        
        # Click register button
        home_page.click_register()
        
        # Register new user
        register_page = RegisterPage(driver, base_url)
        register_page.register("Test User", "testuser@booknook.com", "Password123")
        
        # Verify success message appears
        wait = WebDriverWait(driver, 10)
        success_msg = wait.until(
            EC.visibility_of_element_located((By.ID, "successMessage"))
        )
        assert "successful" in success_msg.text.lower()

class TestBookNookLogin:
    """Test suite for user login."""
    
    def test_valid_login(self, driver, base_url):
        """Test successful login with valid credentials."""
        driver.get(base_url)
        home_page = HomePage(driver, base_url)
        
        # Click login button
        home_page.click_login()
        
        # Perform login
        login_page = LoginPage(driver, base_url)
        login_page.login("testuser@booknook.com", "Password123")
        
        # Verify success message
        wait = WebDriverWait(driver, 10)
        success_msg = wait.until(
            EC.visibility_of_element_located((By.ID, "successMessage"))
        )
        assert "successful" in success_msg.text.lower()
    
    def test_invalid_login_credentials(self, driver, base_url):
        """Test login with invalid credentials."""
        driver.get(base_url)
        home_page = HomePage(driver, base_url)
        
        # Click login button
        home_page.click_login()
        
        # Attempt login with wrong password
        login_page = LoginPage(driver, base_url)
        login_page.login("testuser@booknook.com", "WrongPassword")
        
        # Verify error message
        wait = WebDriverWait(driver, 10)
        error_msg = wait.until(
            EC.visibility_of_element_located((By.ID, "errorMessage"))
        )
        assert "invalid" in error_msg.text.lower()

class TestBookNookBrowse:
    """Test suite for browsing books."""
    
    def test_browse_books_list(self, driver, base_url):
        """Test viewing books list on home page."""
        driver.get(base_url)
        home_page = HomePage(driver, base_url)
        
        # Verify books are displayed
        book_count = home_page.get_book_count()
        assert book_count > 0, "No books found on page"
        assert book_count == 5, "Expected 5 books to be displayed"

class TestBookNookCart:
    """Test suite for shopping cart operations."""
    
    def test_add_book_to_cart(self, driver, base_url):
        """Test adding a book to cart and verifying cart total."""
        driver.get(base_url)
        
        # First login
        home_page = HomePage(driver, base_url)
        home_page.click_login()
        login_page = LoginPage(driver, base_url)
        login_page.login("testuser@booknook.com", "Password123")
        
        # Wait for login success
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located((By.ID, "successMessage")))
        
        # Click add to cart for first book
        home_page.click_add_to_cart_for_first_book()
        
        # Enter quantity
        cart_page = CartPage(driver, base_url)
        cart_page.enter_quantity(2)
        cart_page.click_add_to_cart_submit()
        
        # Verify cart total is displayed
        wait.until(EC.visibility_of_element_located((By.ID, "cartSection")))
        cart_total = cart_page.get_cart_total()
        assert float(cart_total) > 0, "Cart total should be greater than 0"

class TestBookNookCheckout:
    """Test suite for checkout process."""
    
    def test_place_order_and_verify_confirmation(self, driver, base_url):
        """Test placing an order and verifying confirmation."""
        driver.get(base_url)
        
        # Login
        home_page = HomePage(driver, base_url)
        home_page.click_login()
        login_page = LoginPage(driver, base_url)
        login_page.login("testuser@booknook.com", "Password123")
        
        # Wait for login
        wait = WebDriverWait(driver, 10)
        wait.until(EC.visibility_of_element_located((By.ID, "successMessage")))
        
        # Add to cart
        home_page.click_add_to_cart_for_first_book()
        cart_page = CartPage(driver, base_url)
        cart_page.enter_quantity(1)
        cart_page.click_add_to_cart_submit()
        
        # Wait for cart section
        wait.until(EC.visibility_of_element_located((By.ID, "cartSection")))
        
        # Checkout
        cart_page.click_checkout()
        
        # Verify confirmation message
        assert cart_page.is_confirmation_visible(), "Confirmation message should be visible"
