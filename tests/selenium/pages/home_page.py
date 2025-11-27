from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    """Home page object model."""
    
    # Locators
    LOGIN_BTN = (By.XPATH, "//button[contains(text(), 'Login')]")
    REGISTER_BTN = (By.XPATH, "//button[contains(text(), 'Register')]")
    BOOK_CARDS = (By.CLASS_NAME, "book-card")
    ADD_TO_CART_BTNS = (By.XPATH, "//button[contains(text(), 'Add to Cart')]")
    
    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)
    
    def click_login(self):
        """Click login button."""
        self.click_element(self.LOGIN_BTN)
    
    def click_register(self):
        """Click register button."""
        self.click_element(self.REGISTER_BTN)
    
    def get_book_count(self):
        """Get number of books displayed."""
        books = self.driver.find_elements(*self.BOOK_CARDS)
        return len(books)
    
    def click_add_to_cart_for_first_book(self):
        """Click add to cart for first book."""
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BTNS)
        if buttons:
            buttons[0].click()
