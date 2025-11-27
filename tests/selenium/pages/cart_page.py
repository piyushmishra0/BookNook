from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    """Cart and checkout page object model."""
    
    # Locators
    QUANTITY_INPUT = (By.ID, "cartQuantity")
    ADD_TO_CART_SUBMIT = (By.XPATH, "//div[@id='cartModal']//button[contains(text(), 'Add to Cart')]")
    CHECKOUT_BTN = (By.XPATH, "//button[contains(text(), 'Proceed to Checkout')]")
    CONFIRMATION_MSG = (By.ID, "confirmationMessage")
    CART_ORDER_ID = (By.ID, "cartOrderId")
    CART_TOTAL = (By.ID, "cartTotal")
    
    def __init__(self, driver, base_url):
        super().__init__(driver, base_url)
    
    def enter_quantity(self, quantity):
        """Enter quantity in cart form."""
        self.send_keys(self.QUANTITY_INPUT, str(quantity))
    
    def click_add_to_cart_submit(self):
        """Click add to cart submit button."""
        self.click_element(self.ADD_TO_CART_SUBMIT)
    
    def click_checkout(self):
        """Click checkout button."""
        self.click_element(self.CHECKOUT_BTN)
    
    def get_order_id(self):
        """Get order ID from cart."""
        return self.get_text(self.CART_ORDER_ID)
    
    def get_cart_total(self):
        """Get cart total."""
        return self.get_text(self.CART_TOTAL)
    
    def is_confirmation_visible(self):
        """Check if confirmation message is visible."""
        return self.is_element_visible(self.CONFIRMATION_MSG)
