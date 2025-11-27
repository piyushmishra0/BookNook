from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    """Login page object model."""
    
    # Locators using XPath
    EMAIL_INPUT = (By.ID, "loginEmail")
    PASSWORD_INPUT = (By.ID, "loginPassword")
    LOGIN_SUBMIT_BTN = (By.XPATH, "//button[contains(text(), 'Login')]")
    
    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)
    
    def enter_email(self, email):
        """Enter email in login form."""
        self.send_keys(self.EMAIL_INPUT, email)
    
    def enter_password(self, password):
        """Enter password in login form."""
        self.send_keys(self.PASSWORD_INPUT, password)
    
    def click_login_submit(self):
        """Click login submit button."""
        self.click_element(self.LOGIN_SUBMIT_BTN)
    
    def login(self, email, password):
        """Perform login with email and password."""
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_submit()
