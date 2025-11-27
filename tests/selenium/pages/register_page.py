from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class RegisterPage(BasePage):
    """Register page object model."""
    
    # Locators
    NAME_INPUT = (By.ID, "registerName")
    EMAIL_INPUT = (By.ID, "registerEmail")
    PASSWORD_INPUT = (By.ID, "registerPassword")
    REGISTER_SUBMIT_BTN = (By.XPATH, "//div[@id='registerModal']//button[contains(text(), 'Register')]")
    
    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)
    
    def enter_name(self, name):
        """Enter name in register form."""
        self.send_keys(self.NAME_INPUT, name)
    
    def enter_email(self, email):
        """Enter email in register form."""
        self.send_keys(self.EMAIL_INPUT, email)
    
    def enter_password(self, password):
        """Enter password in register form."""
        self.send_keys(self.PASSWORD_INPUT, password)
    
    def click_register_submit(self):
        """Click register submit button."""
        self.click_element(self.REGISTER_SUBMIT_BTN)
    
    def register(self, name, email, password):
        """Perform registration with all fields."""
        self.enter_name(name)
        self.enter_email(email)
        self.enter_password(password)
        self.click_register_submit()
