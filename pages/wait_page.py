from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class WaitsPage:

    START_BUTTON = (By.XPATH, "//button[text()='Start']")
    HELLO_TEXT = (By.ID, "finish")

    def __init__(self, driver):
        self.driver = driver

    def click_start_button(self):
        self.driver.find_element(*self.START_BUTTON).click()

        wait = WebDriverWait(self.driver, 10)

        text = wait.until(
            EC.visibility_of_element_located(self.HELLO_TEXT)
        )

        return text.is_displayed()