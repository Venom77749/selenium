from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def get_product_name(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text

    def get_product_price(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text

    def add_product_to_basket(self):
        button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        button.click()

    def should_be_product_added_to_basket(self, product_name):
        message_product_name = self.browser.find_element(
            *ProductPageLocators.SUCCESS_MESSAGE_PRODUCT_NAME
        ).text
        assert product_name == message_product_name, (
            f"Product name in message '{message_product_name}' "
            f"does not match '{product_name}'"
        )

    def should_be_basket_total_equal_product_price(self, product_price):
        basket_total = self.browser.find_element(
            *ProductPageLocators.BASKET_TOTAL_MESSAGE
        ).text
        assert product_price == basket_total, (
            f"Basket total '{basket_total}' does not match product price '{product_price}'"
        )

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*ProductPageLocators.SUCCESS_MESSAGE), (
            "Success message is presented, but should not be"
        )

    def should_be_disappeared_success_message(self):
        assert self.is_disappeared(*ProductPageLocators.SUCCESS_MESSAGE), (
            "Success message is not disappeared"
        )
