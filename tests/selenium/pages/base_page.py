from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    """Base page class with common methods."""
    
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 10)
    
    def navigate(self, path=""):
        """Navigate to a specific URL."""
        self.driver.get(f"{self.base_url}{path}")
    
    def find_element(self, locator):
        """Find element using wait."""
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def find_clickable_element(self, locator):
        """Find and wait for element to be clickable."""
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def click_element(self, locator):
        """Click on element."""
        element = self.find_clickable_element(locator)
        element.click()
    
    def send_keys(self, locator, text):
        """Send text to element."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        """Get text from element."""
        element = self.find_element(locator)
        return element.text
    
    def is_element_visible(self, locator):
        """Check if element is visible."""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False
